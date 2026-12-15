
import numpy as np
import scipy.sparse as sp

from fem.p1p2_shape_functions import get_triangle_quadrature, eval_reference_basis


def assemble_mass_matrix(mesh, degree=2, quad_order=4):
    """
    Assemble derivatives matrix A_ij = int_Omega phi_j . d/dx_comp (phi_i) dx
    """
    conn = mesh.get_connectivity(degree)
    coords = mesh.get_dof_coords(degree)
    n_dofs = len(coords)
    n_elems, n_loc = conn.shape

    q_pts, q_wts = get_triangle_quadrature(quad_order)
    phi, dphi = eval_reference_basis(degree, q_pts)

    # Local stiffness matrices: (n_elems, n_loc, n_loc)
    # A_loc[e, i, j] = sum_q w_q * detJ_e * (phi[q, i] phi[q, j])
    A_loc = np.einsum('qi,qj,q,e->eij', phi, phi, q_wts, mesh.detJ)

    # Assemble global sparse matrix
    row_idx = np.repeat(conn[:, :, None], n_loc, axis=2).ravel()
    col_idx = np.repeat(conn[:, None, :], n_loc, axis=1).ravel()
    A = sp.coo_matrix((A_loc.ravel(), (row_idx, col_idx)), shape=(n_dofs, n_dofs)).tocsr()

    return A


def assemble_stiffness_matrix(mesh, degree=2, quad_order=4):
    """
    Assemble global stiffness matrix A_ij = int_Omega grad(phi_j) . grad(phi_i) dx
    """
    conn = mesh.get_connectivity(degree)
    coords = mesh.get_dof_coords(degree)
    n_dofs = len(coords)
    n_elems, n_loc = conn.shape

    q_pts, q_wts = get_triangle_quadrature(quad_order)
    phi, dphi = eval_reference_basis(degree, q_pts)

    # Transform reference gradients to physical gradients for all elements at once:
    # invJT: (n_elems, 2, 2), dphi: (n_q, n_loc, 2) -> grad_phi: (n_elems, n_q, n_loc, 2)
    grad_phi = np.einsum('eab,qib->eqia', mesh.invJT, dphi)

    # Local stiffness matrices: (n_elems, n_loc, n_loc)
    # A_loc[e, i, j] = sum_q w_q * detJ_e * (grad_phi[e, q, i] . grad_phi[e, q, j])
    A_loc = np.einsum('eqia,eqja,q,e->eij', grad_phi, grad_phi, q_wts, mesh.detJ)

    # Assemble global sparse matrix
    row_idx = np.repeat(conn[:, :, None], n_loc, axis=2).ravel()
    col_idx = np.repeat(conn[:, None, :], n_loc, axis=1).ravel()
    A = sp.coo_matrix((A_loc.ravel(), (row_idx, col_idx)), shape=(n_dofs, n_dofs)).tocsr()

    return A


def assemble_dv_i_du_j_matrix(mesh, test_der, base_der, degree=2, quad_order=4):
    """
    Assemble global matrix A_ij = int_Omega (phi_i)_/k (phi_j)_/l dx
    with i: index of the test function, k: index of the Cartesian coord of the derivative of the test func
         j: index of the base function, l: index of the Cartesian coord of the derivative of the base func
    """
    conn = mesh.get_connectivity(degree)
    coords = mesh.get_dof_coords(degree)
    n_dofs = len(coords)
    n_elems, n_loc = conn.shape

    q_pts, q_wts = get_triangle_quadrature(quad_order)
    phi, dphi = eval_reference_basis(degree, q_pts)

    # Transform reference gradients to physical gradients for all elements at once:
    # invJT: (n_elems, 2, 2), dphi: (n_q, n_loc, 2) -> grad_phi: (n_elems, n_q, n_loc, 2)
    grad_phi = np.einsum('eab,qib->eqia', mesh.invJT, dphi)

    # Local stiffness matrices: (n_elems, n_loc, n_loc)
    # A_loc_kl[e, i, j] = sum_q w_q * detJ_e * (grad_phi[e, q, i, k] . grad_phi[e, q, j, l])
    A_loc = np.einsum('eqi,eqj,q,e->eij', grad_phi[:,:,:,test_der], grad_phi[:,:,:,base_der], q_wts, mesh.detJ)

    # Assemble global sparse matrix
    row_idx = np.repeat(conn[:, :, None], n_loc, axis=2).ravel()
    col_idx = np.repeat(conn[:, None, :], n_loc, axis=1).ravel()
    A = sp.coo_matrix((A_loc.ravel(), (row_idx, col_idx)), shape=(n_dofs, n_dofs)).tocsr()

    return A


def assemble_advection_matrix_component(mesh, adv_vel_comp, comp, degree=2, quad_order=4):
    """
    phi_i * a_comp * phi_j/x_comp
    """
    conn = mesh.get_connectivity(degree)
    coords = mesh.get_dof_coords(degree)  # (n_elems, n_loc)  w/ n_loc = n_nodes
    n_dofs = len(coords)
    n_elems, n_loc = conn.shape

    # if callable(vel): ...
    # else: ...
    vel = adv_vel_comp
    vel_mat = vel[conn]

    q_pts, q_wts = get_triangle_quadrature(quad_order)
    phi, dphi = eval_reference_basis(degree, q_pts)

    # Transform reference gradients to physical gradients for all elements at once:
    # invJT: (n_elems, 2, 2), dphi: (n_q, n_loc, 2) -> grad_phi: (n_elems, n_q, n_loc, 2)
    # grad_phi = np.einsum('eab,qib->eqia', mesh.invJT, dphi)
    der_phi = np.einsum('eb,qjb->eqj', mesh.invJT[:,comp,:], dphi)

    # phi(n_q, n_loc), vel_mat(n_elems, n_loc)
    a_comp = np.einsum('qi,ei->eq', phi, vel_mat)

    # Local stiffness matrices: (n_elems, n_loc, n_loc)
    # A_loc[e, i, j] = sum_q w_q * detJ_e * phi[q,i] * a[e,q] * der_phi[e, q, j]
    A_loc = np.einsum('qi,eq,eqj,q,e->eij', phi, a_comp, der_phi, q_wts, mesh.detJ)

    # Assemble global sparse matrix
    row_idx = np.repeat(conn[:, :, None], n_loc, axis=2).ravel()
    col_idx = np.repeat(conn[:, None, :], n_loc, axis=1).ravel()
    A = sp.coo_matrix((A_loc.ravel(), (row_idx, col_idx)), shape=(n_dofs, n_dofs)).tocsr()

    return A


def assemble_advection_matrix(mesh, adv_vel, degree=2, quad_order=4):
    """ """
    adv_vel_x = adv_vel[0]
    adv_vel_y = adv_vel[1]

    Cx = assemble_advection_matrix_component(mesh, adv_vel_x, 0, degree, quad_order)
    Cy = assemble_advection_matrix_component(mesh, adv_vel_y, 1, degree, quad_order)

    return Cx + Cy


def assemble_advection_production_matrix_component(mesh, adv_vel_comp, comp, degree=2, quad_order=4):
    """
    [ phi_i * a_k * phi_k/x_comp ] * u_comp
    """
    conn = mesh.get_connectivity(degree)  # (n_elems, n_loc)  w/ n_loc = n_nodes
    coords = mesh.get_dof_coords(degree)
    n_dofs = len(coords)
    n_elems, n_loc = conn.shape

    vel = adv_vel_comp
    vel_mat = vel[conn]   # (n_elems, n_loc)

    q_pts, q_wts = get_triangle_quadrature(quad_order)
    phi, dphi = eval_reference_basis(degree, q_pts)

    # Transform reference gradients to physical gradients for all elements at once:
    # invJT: (n_elems, 2, 2), dphi: (n_q, n_loc, 2) -> grad_phi: (n_elems, n_q, n_loc, 2)
    # grad_phi = np.einsum('eab,qib->eqia', mesh.invJT, dphi)
    der_phi = np.einsum('eb,qkb->eqk', mesh.invJT[:,comp,:], dphi)

    # Local stiffness matrices: (n_elems, n_loc, n_loc)
    # A_loc[e, i, j] = sum_q w_q * detJ_e * phi[q,i] * a[e,q] * der_phi[e, q, j]
    A_loc = np.einsum('qi,qj,ek,eqk,q,e->eij', phi, phi, vel_mat, der_phi, q_wts, mesh.detJ)

    # Assemble global sparse matrix
    row_idx = np.repeat(conn[:, :, None], n_loc, axis=2).ravel()
    col_idx = np.repeat(conn[:, None, :], n_loc, axis=1).ravel()
    A = sp.coo_matrix((A_loc.ravel(), (row_idx, col_idx)), shape=(n_dofs, n_dofs)).tocsr()

    return A


def assemble_derivative_matrix(mesh, derivative_comp, degree_test=1, degree_base=2, quad_order=4):
    """
    Assemble derivatives matrix A_ij = int_Omega d(phi_i)/dx_comp  · phi_j dx
    """
    degree_1 = degree_test
    degree_2 = degree_base

    conn_1 = mesh.get_connectivity(degree_1)
    coords_1 = mesh.get_dof_coords(degree_1)
    n_dofs_1 = len(coords_1)
    n_elems_1, n_loc_1 = conn_1.shape

    conn_2 = mesh.get_connectivity(degree_2)
    coords_2 = mesh.get_dof_coords(degree_2)
    n_dofs_2 = len(coords_2)
    n_elems, n_loc_2 = conn_2.shape

    q_pts, q_wts = get_triangle_quadrature(quad_order)
    phi_1, dphi_1 = eval_reference_basis(degree_1, q_pts)
    phi_2, dphi_2 = eval_reference_basis(degree_2, q_pts)

    # Transform reference gradients to physical gradients for all elements at once:
    # invJT: (n_elems, 2, 2), dphi: (n_q, n_loc, 2) -> grad_phi: (n_elems, n_q, n_loc, 2)
    der_phi_2 = np.einsum('eb,qib->eqi', mesh.invJT[:,derivative_comp,:], dphi_2)

    # Local stiffness matrices: (n_elems, n_loc, n_loc)
    # A_loc[e, i, j] = sum_q w_q * detJ_e * (der_phi_2[e, q, i] phi_1[q, j])
    A_loc = np.einsum('eqi,qj,q,e->eij', der_phi_2, phi_1, q_wts, mesh.detJ)

    # Assemble global sparse matrix
    row_idx = np.repeat(conn_2[:, :, None], n_loc_1, axis=2).ravel()
    col_idx = np.repeat(conn_1[:, None, :], n_loc_2, axis=1).ravel()
    A = sp.coo_matrix((A_loc.ravel(), (row_idx, col_idx)), shape=(n_dofs_2, n_dofs_1)).tocsr()

    return A


# Old implementation only meant for P1P2 mesh in Stokes and Navier-Stokes problems
# def assemble_derivative_matrix(mesh, derivative_comp, quad_order=4):
#     """
#     Assemble derivatives matrix A_ij = int_Omega phi_i . d/dx_comp (phi_j) dx
#     """
#     degree_1, degree_2 = 1, 2
# 
#     conn_1 = mesh.get_connectivity(degree_1)
#     coords_1 = mesh.get_dof_coords(degree_1)
#     n_dofs_1 = len(coords_1)
#     n_elems_1, n_loc_1 = conn_1.shape
# 
#     conn_2 = mesh.get_connectivity(degree_2)
#     coords_2 = mesh.get_dof_coords(degree_2)
#     n_dofs_2 = len(coords_2)
#     n_elems, n_loc_2 = conn_2.shape
# 
#     q_pts, q_wts = get_triangle_quadrature(quad_order)
#     phi_1, dphi_1 = eval_reference_basis(degree_1, q_pts)
#     phi_2, dphi_2 = eval_reference_basis(degree_2, q_pts)
# 
#     # Transform reference gradients to physical gradients for all elements at once:
#     # invJT: (n_elems, 2, 2), dphi: (n_q, n_loc, 2) -> grad_phi: (n_elems, n_q, n_loc, 2)
#     der_phi_2 = np.einsum('eb,qib->eqi', mesh.invJT[:,derivative_comp,:], dphi_2)
# 
#     # Local stiffness matrices: (n_elems, n_loc, n_loc)
#     # A_loc[e, i, j] = sum_q w_q * detJ_e * (der_phi_2[e, q, i] phi_1[q, j])
#     A_loc = np.einsum('eqi,qj,q,e->eij', der_phi_2, phi_1, q_wts, mesh.detJ)
# 
#     # Assemble global sparse matrix
#     row_idx = np.repeat(conn_2[:, :, None], n_loc_1, axis=2).ravel()
#     col_idx = np.repeat(conn_1[:, None, :], n_loc_2, axis=1).ravel()
#     A = sp.coo_matrix((A_loc.ravel(), (row_idx, col_idx)), shape=(n_dofs_2, n_dofs_1)).tocsr()
# 
#     return A


def assemble_rhs(mesh, degree=1, rhs_fn=None, quad_order=4):
    """ Assemble load vector b_i = int_Omega f(x) phi_i(x) dx."""
    conn = mesh.get_connectivity(degree)
    coords = mesh.get_dof_coords(degree)
    n_dofs = len(coords)

    q_pts, q_wts = get_triangle_quadrature(quad_order)
    phi, dphi = eval_reference_basis(degree, q_pts)

    b = np.zeros(n_dofs)
    if rhs_fn is not None:
        # Map quadrature points to physical space: x_q = v0 + J * xi_q -> (n_elems, n_q, 2)
        v0 = mesh.vertices[mesh.elements[:, 0]]
        phys_q = v0[:, None, :] + np.einsum('eab,qb->eqa', mesh.J, q_pts)
        f_vals = rhs_fn(phys_q[:, :, 0], phys_q[:, :, 1])  # (n_elems, n_q)

        b_loc = np.einsum('eq,qi,q,e->ei', f_vals, phi, q_wts, mesh.detJ)
        np.add.at(b, conn, b_loc)

    return b


def assemble_stokes_p1p2(mesh, **params):
    """ """
    nu = params.get("nu", 1.0)

    K = assemble_stiffness_matrix(mesh, degree=2, quad_order=4)
    Gx = assemble_derivative_matrix(mesh, derivative_comp=0, quad_order=4)
    Gy = assemble_derivative_matrix(mesh, derivative_comp=1, quad_order=4)

    n_u = K.shape[0]
    n_p = Gx.shape[1]
    Z_uu = sp.csr_matrix((n_u, n_u))
    Z_pp = sp.csr_matrix((n_p, n_p))

    return sp.bmat(
        [
            [nu * K, Z_uu, -Gx],
            [Z_uu, nu * K, -Gy],
            [-Gx.T, -Gy.T, Z_pp],
        ],
        format="csr",
    )


def assemble_navier_cauchy_p1p2(mesh, **params):
    """ """
    mu = params.get("mu", 1.0)
    lam = params.get("lambda", 1.0)

    K = assemble_stiffness_matrix(mesh, degree=2, quad_order=4)
    Kxx = assemble_dv_i_du_j_matrix(mesh, test_der=0, base_der=0, degree=2, quad_order=4)
    Kxy = assemble_dv_i_du_j_matrix(mesh, test_der=0, base_der=1, degree=2, quad_order=4)
    Kyx = assemble_dv_i_du_j_matrix(mesh, test_der=1, base_der=0, degree=2, quad_order=4)
    Kyy = assemble_dv_i_du_j_matrix(mesh, test_der=1, base_der=1, degree=2, quad_order=4)

    # n_u = K.shape[0]
    # n_p = Gx.shape[1]
    # Z_uu = sp.csr_matrix((n_u, n_u))
    # Z_pp = sp.csr_matrix((n_p, n_p))

    return sp.bmat(
        [
            [ mu * K + mu * Kxx + lam * Kxx ,          mu * Kyx + lam * Kxy ],
            [          mu * Kxy + lam * Kyx , mu * K + mu * Kyy + lam * Kyy ]
        ],
        format="csr",
    )

def assemble_linearized_navier_stokes_p1p2(mesh, **params):
    """  """
    n_nodes_p2 = len(mesh.p2_nodes)

    nu = params.get("nu", 1.0)
    vel = params.get("vel", (np.zeros(n_nodes_p2), np.zeros(n_nodes_p2)))

    K = assemble_stiffness_matrix(mesh, degree=2, quad_order=4)
    Gx = assemble_derivative_matrix(mesh, derivative_comp=0, quad_order=4)
    Gy = assemble_derivative_matrix(mesh, derivative_comp=1, quad_order=4)
    C = assemble_advection_matrix(mesh, vel, degree=2, quad_order=4)

    n_u = K.shape[0]
    n_p = Gx.shape[1]
    Z_uu = sp.csr_matrix((n_u, n_u))
    Z_pp = sp.csr_matrix((n_p, n_p))

    # Dx = sp.csr_matrix((n_u, n_u))
    # Dy = sp.csr_matrix((n_u, n_u))
    Dxx = assemble_advection_production_matrix_component(mesh, vel[0], comp=0, degree=2, quad_order=4)
    Dxy = assemble_advection_production_matrix_component(mesh, vel[0], comp=1, degree=2, quad_order=4)
    Dyx = assemble_advection_production_matrix_component(mesh, vel[1], comp=0, degree=2, quad_order=4)
    Dyy = assemble_advection_production_matrix_component(mesh, vel[1], comp=1, degree=2, quad_order=4)

    return sp.bmat(
        [
            [nu * K + C + Dxx,       Z_uu + Dxy,  -Gx],
            [      Z_uu + Dyx, nu * K + C + Dyy,  -Gy],
            [           -Gx.T,            -Gy.T, Z_pp],
        ],
        format="csr",
    )



