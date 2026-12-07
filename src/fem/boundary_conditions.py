
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla

# old implementation
def apply_dirichlet(A, rhs, dof_indices, values):
    """Enforce Dirichlet boundary conditions strongly on a CSR matrix."""
    A_lil = A.tolil()
    rhs_mod = rhs.copy()
    for dof, val in zip(dof_indices, values):
        A_lil.rows[dof] = [dof]
        A_lil.data[dof] = [1.0]
        rhs_mod[dof] = val

    # Eliminate column contributions for symmetry/clean conditioning
    A_csr = A_lil.tocsr()
    dof_set = set(int(d) for d in dof_indices)
    for r in range(A_csr.shape[0]):
        if r in dof_set:
            continue
        start, end = A_csr.indptr[r], A_csr.indptr[r + 1]
        for idx in range(start, end):
            c = A_csr.indices[idx]
            if c in dof_set:
                rhs_mod[r] -= A_csr.data[idx] * rhs_mod[c]
                A_csr.data[idx] = 0.0
    A_csr.eliminate_zeros()
    return A_csr, rhs_mod


def solve_dirichlet_partitioned(A, b, dirichlet_dofs, dirichlet_vals):
    """
    Solve partitioned system:
        A_uu u_u = b_u - A_ud u_d
        r_d      = A_du u_u + A_dd u_d   (raw unlifted row action on Dirichlet DOFs)
    Returns full solution u and boundary reaction vector r_d.
    """
    A_csr = A.tocsr()
    b = np.asarray(b, dtype=float)
    n_total = A_csr.shape[0]

    d_dofs = np.unique(np.asarray(dirichlet_dofs, dtype=int))
    u_d = np.asarray(dirichlet_vals, dtype=float)
    # If dirichlet_dofs/vals weren't pre-deduplicated, map cleanly:
    d_map = dict(zip(np.asarray(dirichlet_dofs, dtype=int), np.asarray(dirichlet_vals, dtype=float)))
    u_d = np.array([d_map[i] for i in d_dofs], dtype=float)

    is_dirichlet = np.zeros(n_total, dtype=bool)
    is_dirichlet[d_dofs] = True
    u_dofs = np.where(~is_dirichlet)[0]

    print(f"u_dofs: \n {u_dofs}")
    print(f"d_dofs: \n {d_dofs}")

    A_uu = A_csr[u_dofs, :][:, u_dofs]
    A_ud = A_csr[u_dofs, :][:, d_dofs]
    A_du = A_csr[d_dofs, :][:, u_dofs]
    A_dd = A_csr[d_dofs, :][:, d_dofs]

    rhs_u = b[u_dofs] - A_ud @ u_d
    u_u = spla.spsolve(A_uu.tocsc(), rhs_u)

    # Assemble full solution vector
    u = np.empty(n_total, dtype=float)
    u[u_dofs] = u_u
    u[d_dofs] = u_d

    # Boundary reaction/forcing values on Dirichlet DOFs
    # (Subtract b[d_dofs] if your discrete residual is A u - b)
    f_d = A_du @ u_u + A_dd @ u_d

    return u, f_d, u_dofs, d_dofs
