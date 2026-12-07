
import numpy as np

class TriMesh:
    def __init__(self, vertices, elements, physical_entities):
        self.vertices = np.asarray(vertices, dtype=float)
        self.elements = np.asarray(elements, dtype=int)
        self.physical_entities = physical_entities
        self._ensure_ccw()
        self._build_edges_and_p2()
        self._compute_geometry()

    def _ensure_ccw(self):
        """Ensure all triangles have counter-clockwise vertex ordering."""
        v0 = self.vertices[self.elements[:, 0]]
        v1 = self.vertices[self.elements[:, 1]]
        v2 = self.vertices[self.elements[:, 2]]
        # 2 * signed area = det([v1 - v0, v2 - v0])
        detJ = (v1[:, 0] - v0[:, 0]) * (v2[:, 1] - v0[:, 1]) - \
               (v1[:, 1] - v0[:, 1]) * (v2[:, 0] - v0[:, 0])
        flip = detJ < 0
        self.elements[flip, 1], self.elements[flip, 2] = (
            self.elements[flip, 2].copy(), self.elements[flip, 1].copy()
        )

    def _build_edges_and_p2(self):
        """Extract unique edges, boundary edges, and build P2 connectivity."""
        n_verts = len(self.vertices)
        n_elems = len(self.elements)

        # Local edges follow: (0,1)->node 3, (1,2)->node 4, (2,0)->node 5
        local_edges = np.array([[0, 1], [1, 2], [2, 0]])
        # Shape: (n_elems, 3, 2)
        all_edges = self.elements[:, local_edges].reshape(-1, 2)
        all_edges_sorted = np.sort(all_edges, axis=1)

        # Find unique edges and inverse mapping
        unique_edges, inverse_idx, counts = np.unique(
            all_edges_sorted, axis=0, return_inverse=True, return_counts=True
        )
        self.edges = unique_edges
        self.elem_to_edge = inverse_idx.reshape(n_elems, 3)
        self.boundary_edges = unique_edges[counts == 1]

        # P2 nodes: first n_verts are P1 vertices, next n_edges are edge midpoints
        midpoints = 0.5 * (self.vertices[unique_edges[:, 0]] + self.vertices[unique_edges[:, 1]])
        self.p2_nodes = np.vstack([self.vertices, midpoints])
        self.p2_elements = np.hstack([self.elements, n_verts + self.elem_to_edge])

    def _compute_geometry(self):
        """Precompute affine map Jacobians J_K, det(J_K), inv(J_K)^T, and h_K."""
        v0 = self.vertices[self.elements[:, 0]]
        v1 = self.vertices[self.elements[:, 1]]
        v2 = self.vertices[self.elements[:, 2]]

        # J_K = [v1 - v0, v2 - v0] -> shape (n_elems, 2, 2)
        self.J = np.zeros((len(self.elements), 2, 2))
        self.J[:, :, 0] = v1 - v0
        self.J[:, :, 1] = v2 - v0

        self.detJ = self.J[:, 0, 0] * self.J[:, 1, 1] - self.J[:, 0, 1] * self.J[:, 1, 0]
        self.areas = 0.5 * self.detJ

        # J^{-T} for transforming reference gradients: grad_x = J^{-T} grad_hat
        self.invJT = np.zeros_like(self.J)
        self.invJT[:, 0, 0] =  self.J[:, 1, 1] / self.detJ
        self.invJT[:, 0, 1] = -self.J[:, 1, 0] / self.detJ
        self.invJT[:, 1, 0] = -self.J[:, 0, 1] / self.detJ
        self.invJT[:, 1, 1] =  self.J[:, 0, 0] / self.detJ

        # Element diameter h_K (max edge length)
        l0 = np.linalg.norm(v1 - v0, axis=1)
        l1 = np.linalg.norm(v2 - v1, axis=1)
        l2 = np.linalg.norm(v0 - v2, axis=1)
        self.h = np.maximum(l0, np.maximum(l1, l2))

    def get_dof_coords(self, degree=1):
        return self.vertices if degree == 1 else self.p2_nodes

    def get_connectivity(self, degree=1):
        return self.elements if degree == 1 else self.p2_elements

    def get_boundary_dofs(self, degree=1, entity=None, marker_fn=None):
        if entity is not None:
            if not isinstance(self.physical_entities, dict) or entity not in self.physical_entities:
                raise KeyError(f"Boundary '{entity}' not found in physical_entities.")

            raw_bnd = np.asarray(self.physical_entities[entity]['node_ids'], dtype=int).ravel()
            # If raw_bnd contains Gmsh node tags outside 0..n_verts-1, map via node_ids lookup first
            bnd_verts = np.unique(raw_bnd)

            if degree == 1:
                bnd_dofs = bnd_verts
            elif degree == 2:
                in_bnd = np.zeros(len(self.vertices), dtype=bool)
                in_bnd[bnd_verts] = True
                # Edge belongs to this boundary if both endpoints are boundary vertices
                bnd_edge_mask = in_bnd[self.edges[:, 0]] & in_bnd[self.edges[:, 1]]
                bnd_edge_ids = np.where(bnd_edge_mask)[0]
                bnd_midpoints = len(self.vertices) + bnd_edge_ids
                bnd_dofs = np.concatenate([bnd_verts, bnd_midpoints])
            else:
                raise ValueError("degree must be 1 or 2.")
        else:
            bnd_verts = np.unique(self.boundary_edges)
            if degree == 1:
                bnd_dofs = bnd_verts
            elif degree == 2:
                bnd_edge_mask = np.bincount(self.elem_to_edge.ravel(), minlength=len(self.edges)) == 1
                bnd_midpoints = len(self.vertices) + np.where(bnd_edge_mask)[0]
                bnd_dofs = np.concatenate([bnd_verts, bnd_midpoints])
            else:
                raise ValueError("degree must be 1 or 2.")

        if marker_fn is not None:
            coords = self.get_dof_coords(degree)
            bnd_coords = coords[bnd_dofs]
            bnd_dofs = bnd_dofs[marker_fn(bnd_coords[:, 0], bnd_coords[:, 1])]

        return np.unique(bnd_dofs)

