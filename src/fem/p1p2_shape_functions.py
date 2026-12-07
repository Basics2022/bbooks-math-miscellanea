
import numpy as np

# ==============================================================================
# 2. QUADRATURE & REFERENCE BASIS FUNCTIONS (P1 & P2)
# ==============================================================================
def get_triangle_quadrature(order=4):
    """Symmetric Gaussian quadrature rules on the reference triangle (area = 0.5).
    Returns:
        pts: shape (n_q, 2)  x, y coords. of quadrature points
        wts: shape (n_q)
    """
    if order <= 1:
        pts = np.array([[1/3, 1/3]])
        wts = np.array([0.5])
    elif order == 2:
        pts = np.array([[1/6, 1/6], [2/3, 1/6], [1/6, 2/3]])
        wts = np.array([1/6, 1/6, 1/6])
    else:  # Order 4 (6 points, exact for polynomials up to degree 4)
        a1, b1 = 0.091576213509771, 0.816847572980459
        a2, b2 = 0.445948490915965, 0.108103018168070
        w1, w2 = 0.109951743655322 * 0.5, 0.223381589678011 * 0.5
        pts = np.array([
            [a1, a1], [b1, a1], [a1, b1],
            [a2, a2], [b2, a2], [a2, b2]
        ])
        wts = np.array([w1, w1, w1, w2, w2, w2])
    return pts, wts


def eval_reference_basis(degree, pts):
    """
    Evaluate basis functions phi_i and reference gradients grad_hat(phi_i)
    at quadrature points pts (shape: n_q x 2).
    Returns:
        phi: shape (n_q, n_loc)
        dphi: shape (n_q, n_loc, 2)
    """
    xi, eta = pts[:, 0], pts[:, 1]
    l0 = 1.0 - xi - eta
    l1 = xi
    l2 = eta

    if degree == 1:
        phi = np.column_stack([l0, l1, l2])
        dphi = np.zeros((len(pts), 3, 2))
        dphi[:, 0, :] = [-1.0, -1.0]
        dphi[:, 1, :] = [ 1.0,  0.0]
        dphi[:, 2, :] = [ 0.0,  1.0]
        return phi, dphi

    elif degree == 2:
        # Vertices: l_i (2 l_i - 1), Midpoints: 4 l_i l_j
        phi = np.column_stack([
            l0 * (2*l0 - 1),  # 0: (0,0)
            l1 * (2*l1 - 1),  # 1: (1,0)
            l2 * (2*l2 - 1),  # 2: (0,1)
            4 * l0 * l1,      # 3: mid-point of edge (0,1), node (.5,.0)
            4 * l1 * l2,      # 4: mid-point of edge (1,2), node (.5,.5)
            4 * l2 * l0       # 5: mid-point of edge (2,0), node (.0,.5)
        ])
        dphi = np.zeros((len(pts), 6, 2))
        # grad_hat(l0) = (-1, -1), grad_hat(l1) = (1, 0), grad_hat(l2) = (0, 1)
        dl0 = np.array([-1.0, -1.0])
        dl1 = np.array([ 1.0,  0.0])
        dl2 = np.array([ 0.0,  1.0])

        dphi[:, 0, :] = (4*l0 - 1)[:, None] * dl0
        dphi[:, 1, :] = (4*l1 - 1)[:, None] * dl1
        dphi[:, 2, :] = (4*l2 - 1)[:, None] * dl2
        dphi[:, 3, :] = 4 * (l0[:, None] * dl1 + l1[:, None] * dl0)
        dphi[:, 4, :] = 4 * (l1[:, None] * dl2 + l2[:, None] * dl1)
        dphi[:, 5, :] = 4 * (l2[:, None] * dl0 + l0[:, None] * dl2)
        return phi, dphi
    else:
        raise ValueError("Only degree 1 and 2 are supported.")


