
import numpy as np
import gmsh


class GmshTri():
    """  """
    def __init__(self):
        pass

    def __call__(self, label=None, **params):
        if ( label == "rectangle" ):
            return _build_rectangular_mesh(**params)
        elif ( label == "rectangular channel" ):
            return _build_rectangular_channel_mesh(**params)
        elif ( label == "backward-facing step" ):
            return _build_backward_facing_step_mesh(**params)
        elif ( label == "bump" ):
            return _build_bump_mesh(**params)
        elif ( label == "cylinder in channel" ):
            return _build_cylinder_in_channel_mesh(**params)
        else:
            print("In mesh/examples/GmshTri")
            print("label: 'rectangle', 'rectangular channel', 'backward-facing step', 'bump', 'cylinder in channel'")
            return None, None, None


def _build_rectangular_mesh(**params):
    """  """

    gmsh.initialize()
    gmsh.model.add("rect_2d")
    
    # 1. Define vertices (x, y, z, target_mesh_size)
    L = params.get("L", 1.0)
    H = params.get("H", 1.0)

    lc_fine = params.get("lc", .05)
    
    #> Points
    p1 = gmsh.model.geo.addPoint(0.0, 0.0, 0.0, lc_fine)  # bottom-left
    p2 = gmsh.model.geo.addPoint(  L, 0.0, 0.0, lc_fine)  # bottom-right
    p3 = gmsh.model.geo.addPoint(  L,   H, 0.0, lc_fine)  # top-right
    p4 = gmsh.model.geo.addPoint(0.0,   H, 0.0, lc_fine)  # top-left
    
    # 2. Define boundary sides (lines) and close the 2D domain
    l1 = gmsh.model.geo.addLine(p1, p2)  # bottom wall
    l2 = gmsh.model.geo.addLine(p2, p3)  # right outflow
    l3 = gmsh.model.geo.addLine(p3, p4)  # top wall
    l4 = gmsh.model.geo.addLine(p4, p1)  # left inflow
    
    loop = gmsh.model.geo.addCurveLoop([l1, l2, l3, l4])
    surf = gmsh.model.geo.addPlaneSurface([loop])
    gmsh.model.geo.synchronize()
    
    gmsh.option.setNumber("Mesh.Algorithm", 5)
    gmsh.option.setNumber("Mesh.MeshSizeExtendFromBoundary", 1)
    
    # 3. Define Physical Labels
    region_vars = [[surf], [l1], [l2], [l3], [l4]]
    region_dims = [2, 1, 1, 1, 1]
    region_tags = [100, 10, 20, 30, 40]
    region_labels = ["domain", "bottom", "right", "top", "left"]
    
    for region_var, region_dim, region_tag, region_label in zip(
        region_vars, region_dims, region_tags, region_labels
    ):
        gmsh.model.addPhysicalGroup(region_dim, region_var, region_tag, region_label)
    
    gmsh.model.mesh.generate(2)
    
    # Extract node coordinates and 3-node triangle connectivity (0-based indices)
    node_tags, coords, _ = gmsh.model.mesh.getNodes()
    coords = coords.reshape(-1, 3)
    pts = coords[:, :2]
    tag_to_idx = {tag: i for i, tag in enumerate(node_tags)}
    
    elem_types, _, elem_node_tags = gmsh.model.mesh.getElements(dim=2)
    tri_tags = elem_node_tags[list(elem_types).index(2)].reshape(-1, 3)
    triangles = np.vectorize(tag_to_idx.get)(tri_tags)
    
    physical_entities = {}
    for dim, tag in gmsh.model.getPhysicalGroups():
        name = gmsh.model.getPhysicalName(dim, tag)
        entity_nodes = gmsh.model.mesh.getNodesForPhysicalGroup(dim, tag)
        physical_entities[name] = {
            "node_ids": np.array([tag_to_idx[i] for i in entity_nodes[0]], dtype=int),
            "node_coords": entity_nodes[1].reshape(-1, 3)[:, :2],
        }
    
    gmsh.finalize()

    return coords, triangles, physical_entities


def _build_rectangular_channel_mesh(**params):
    """  """

    gmsh.initialize()
    gmsh.model.add("rect_2d")
    
    # 1. Define vertices (x, y, z, target_mesh_size)
    lc_fine = 0.08
    
    #> Points
    p1 = gmsh.model.geo.addPoint(0.0, 0.0, 0.0, lc_fine)  # bottom-left
    p2 = gmsh.model.geo.addPoint(2.0, 0.0, 0.0, lc_fine)  # bottom-right
    p3 = gmsh.model.geo.addPoint(2.0, 1.0, 0.0, lc_fine)  # top-right
    p4 = gmsh.model.geo.addPoint(0.0, 1.0, 0.0, lc_fine)  # top-left
    
    # 2. Define boundary sides (lines) and close the 2D domain
    l1 = gmsh.model.geo.addLine(p1, p2)  # bottom wall
    l2 = gmsh.model.geo.addLine(p2, p3)  # right outflow
    l3 = gmsh.model.geo.addLine(p3, p4)  # top wall
    l4 = gmsh.model.geo.addLine(p4, p1)  # left inflow
    
    loop = gmsh.model.geo.addCurveLoop([l1, l2, l3, l4])
    surf = gmsh.model.geo.addPlaneSurface([loop])
    gmsh.model.geo.synchronize()
    
    gmsh.option.setNumber("Mesh.Algorithm", 5)
    gmsh.option.setNumber("Mesh.MeshSizeExtendFromBoundary", 1)
    
    # 3. Define Physical Labels
    region_vars = [[surf], [l1, l3], [l2], [l4]]
    region_dims = [2, 1, 1, 1]
    region_tags = [100, 10, 20, 30]
    region_labels = ["domain", "walls", "outflow", "inflow"]
    
    for region_var, region_dim, region_tag, region_label in zip(
        region_vars, region_dims, region_tags, region_labels
    ):
        gmsh.model.addPhysicalGroup(region_dim, region_var, region_tag, region_label)
    
    gmsh.model.mesh.generate(2)
    
    # Extract node coordinates and 3-node triangle connectivity (0-based indices)
    node_tags, coords, _ = gmsh.model.mesh.getNodes()
    coords = coords.reshape(-1, 3)
    pts = coords[:, :2]
    tag_to_idx = {tag: i for i, tag in enumerate(node_tags)}
    
    elem_types, _, elem_node_tags = gmsh.model.mesh.getElements(dim=2)
    tri_tags = elem_node_tags[list(elem_types).index(2)].reshape(-1, 3)
    triangles = np.vectorize(tag_to_idx.get)(tri_tags)
    
    physical_entities = {}
    for dim, tag in gmsh.model.getPhysicalGroups():
        name = gmsh.model.getPhysicalName(dim, tag)
        entity_nodes = gmsh.model.mesh.getNodesForPhysicalGroup(dim, tag)
        physical_entities[name] = {
            "node_ids": np.array([tag_to_idx[i] for i in entity_nodes[0]], dtype=int),
            "node_coords": entity_nodes[1].reshape(-1, 3)[:, :2],
        }
    
    gmsh.finalize()

    return coords, triangles, physical_entities


def _build_backward_facing_step_mesh(**params):
    """  """
    # parameters
    L_step  = params.get('L_step' , 1.0)
    L_total = params.get('L_total', 6.0)
    y_step  = params.get('y_step' , 0.5)
    H       = params.get('H'      , 1.0)
    lc_step = params.get('lc_step',  .05)
    lc_wall = params.get('lc_wall',  .08)
    lc_far  = params.get('lc_far' ,  .2 )
    
    gmsh.initialize()
    gmsh.model.add("backward_facing_step")
    
    geo = gmsh.model.geo
    
    # Counter-clockwise boundary vertices
    p1 = geo.addPoint(0.0,     y_step, 0.0, lc_wall)  # inlet bottom (step top)
    p2 = geo.addPoint(L_step,  y_step, 0.0, lc_step)  # step corner
    p3 = geo.addPoint(L_step,  0.0,    0.0, lc_step)  # step bottom
    p4 = geo.addPoint(L_total, 0.0,    0.0, lc_wall)  # outlet bottom
    p5 = geo.addPoint(L_total, H,      0.0, lc_wall)  # outlet top
    p6 = geo.addPoint(0.0,     H,      0.0, lc_wall)  # inlet top
    
    l1 = geo.addLine(p1, p2)  # step top shelf
    l2 = geo.addLine(p2, p3)  # vertical step face
    l3 = geo.addLine(p3, p4)  # downstream lower wall
    l4 = geo.addLine(p4, p5)  # outlet
    l5 = geo.addLine(p5, p6)  # upper wall
    l6 = geo.addLine(p6, p1)  # inlet
    
    loop = geo.addCurveLoop([l1, l2, l3, l4, l5, l6])
    surf = geo.addPlaneSurface([loop])
    geo.synchronize()
    
    # Local "seed" refinement zone around the re-entrant step corner (L_step, y_step)
    ball_f = gmsh.model.mesh.field.add("Ball")
    gmsh.model.mesh.field.setNumber(ball_f, "XCenter", L_step)
    gmsh.model.mesh.field.setNumber(ball_f, "YCenter", y_step)
    gmsh.model.mesh.field.setNumber(ball_f, "Radius", 0.45)
    gmsh.model.mesh.field.setNumber(ball_f, "VIn", lc_step)
    gmsh.model.mesh.field.setNumber(ball_f, "VOut", lc_far)
    gmsh.model.mesh.field.setAsBackgroundMesh(ball_f)
    
    gmsh.option.setNumber("Mesh.Algorithm", 5)
    
    # 3. Define Physical Labels
    region_vars = [[surf], [l1, l2, l3, l5], [l4], [l6]]
    region_dims = [2, 1, 1, 1]
    region_tags = [100, 10, 20, 30]
    region_labels = ["domain", "walls", "outflow", "inflow"]
    
    for region_var, region_dim, region_tag, region_label in zip(
        region_vars, region_dims, region_tags, region_labels
    ):
        gmsh.model.addPhysicalGroup(region_dim, region_var, region_tag, region_label)
    
    
    gmsh.model.mesh.generate(2)
    
    # 3. Extract node coordinates and triangle connectivity (0-based indices)
    node_tags, coords, _ = gmsh.model.mesh.getNodes()
    coords = coords.reshape(-1, 3)
    pts = coords[:, :2]
    tag_to_idx = {tag: i for i, tag in enumerate(node_tags)}
    
    elem_types, _, elem_node_tags = gmsh.model.mesh.getElements(dim=2)
    tri_mask = elem_types == 2  # 2 = 3-node triangle in Gmsh
    tri_tags = elem_node_tags[list(elem_types).index(2)].reshape(-1, 3)
    triangles = np.vectorize(tag_to_idx.get)(tri_tags)
    
    physical_entities = {}
    for dim, tag in gmsh.model.getPhysicalGroups():
        name = gmsh.model.getPhysicalName(dim, tag)
        entity_nodes = gmsh.model.mesh.getNodesForPhysicalGroup(dim, tag)
        physical_entities[name] = {
            "node_ids": np.array([tag_to_idx[i] for i in entity_nodes[0]], dtype=int),
            "node_coords": entity_nodes[1].reshape(-1, 3)[:, :2],
        }

    gmsh.finalize()

    return coords, triangles, physical_entities


def _build_bump_mesh(**params):
    """  """
    # Parameters
    L, H = 4., 1.
    x_start, x_end = 1.2, 2.2
    bump_h = .2
    n_bump = 36
    lc_bump, lc_wall, lc_far = .05, .1, .2
    
    gmsh.initialize()
    gmsh.model.add("channel_bump")
    geo = gmsh.model.geo
    
    p_bl = geo.addPoint(0.0, 0.0, 0.0, lc_wall)
    p_br = geo.addPoint(L,   0.0, 0.0, lc_wall)
    p_tr = geo.addPoint(L,   H,   0.0, lc_wall)
    p_tl = geo.addPoint(0.0, H,   0.0, lc_wall)
    
    # Smooth cosine-squared bump along lower boundary from x_start to x_end
    xs = np.linspace(x_start, x_end, n_bump)
    ys = bump_h * (np.sin(np.pi * (xs - x_start) / (x_end - x_start)) ** 2)
    
    bump_pts = [geo.addPoint(float(x), float(y), 0.0, lc_bump) for x, y in zip(xs, ys)]
    bump_lines = [geo.addLine(bump_pts[i], bump_pts[i + 1]) for i in range(len(bump_pts) - 1)]
    
    l_flat_left  = geo.addLine(p_bl, bump_pts[0])
    l_flat_right = geo.addLine(bump_pts[-1], p_br)
    l_right      = geo.addLine(p_br, p_tr)
    l_top        = geo.addLine(p_tr, p_tl)
    l_left       = geo.addLine(p_tl, p_bl)
    
    loop = geo.addCurveLoop([l_flat_left, *bump_lines, l_flat_right, l_right, l_top, l_left])
    surf = geo.addPlaneSurface([loop])
    geo.synchronize()
    
    # Refine along the bump segments
    dist_f = gmsh.model.mesh.field.add("Distance")
    gmsh.model.mesh.field.setNumbers(dist_f, "CurvesList", bump_lines)
    gmsh.model.mesh.field.setNumber(dist_f, "Sampling", 100)
    
    thresh_f = gmsh.model.mesh.field.add("Threshold")
    gmsh.model.mesh.field.setNumber(thresh_f, "InField", dist_f)
    gmsh.model.mesh.field.setNumber(thresh_f, "SizeMin", lc_bump)
    gmsh.model.mesh.field.setNumber(thresh_f, "SizeMax", lc_far)
    gmsh.model.mesh.field.setNumber(thresh_f, "DistMin", 0.04)
    gmsh.model.mesh.field.setNumber(thresh_f, "DistMax", 0.55)
    gmsh.model.mesh.field.setAsBackgroundMesh(thresh_f)
    
    gmsh.option.setNumber("Mesh.Algorithm", 5)
    
    # 3. Define Physical Labels
    region_vars = [[surf], [l_flat_left, l_flat_right, l_top]+bump_lines, [l_right], [l_left]]
    region_dims = [2, 1, 1, 1]
    region_tags = [100, 10, 20, 30]
    region_labels = ["domain", "walls", "outflow", "inflow"]
    
    for region_var, region_dim, region_tag, region_label in zip(
        region_vars, region_dims, region_tags, region_labels
    ):
        gmsh.model.addPhysicalGroup(region_dim, region_var, region_tag, region_label)
    
    gmsh.model.mesh.generate(2)
    
    # 3. Extract node coordinates and triangle connectivity (0-based indices)
    node_tags, coords, _ = gmsh.model.mesh.getNodes()
    coords = coords.reshape(-1, 3)
    pts = coords[:, :2]
    tag_to_idx = {tag: i for i, tag in enumerate(node_tags)}
    
    elem_types, _, elem_node_tags = gmsh.model.mesh.getElements(dim=2)
    tri_mask = elem_types == 2  # 2 = 3-node triangle in Gmsh
    tri_tags = elem_node_tags[list(elem_types).index(2)].reshape(-1, 3)
    triangles = np.vectorize(tag_to_idx.get)(tri_tags)
    
    physical_entities = {}
    for dim, tag in gmsh.model.getPhysicalGroups():
        name = gmsh.model.getPhysicalName(dim, tag)
        entity_nodes = gmsh.model.mesh.getNodesForPhysicalGroup(dim, tag)
        physical_entities[name] = {
            "node_ids": np.array([tag_to_idx[i] for i in entity_nodes[0]], dtype=int),
            "node_coords": entity_nodes[1].reshape(-1, 3)[:, :2],
        }
    gmsh.finalize()

    return coords, triangles, physical_entities


def _build_cylinder_in_channel_mesh(**params):
    """  """

    gmsh.initialize()
    gmsh.model.add("channel_cylinder")
    
    geo = gmsh.model.geo
    
    # Parameters
    L = params.get("L", 5.0)
    H = params.get("H", 1.0)

    cx = params.get("cx", 1.2)
    cy = params.get("cy",  .5)
    r  = params.get("r" ,  .2)

    lc_wall = params.get("lc_wall", .06)
    lc_cyl  = params.get("lc_cyl" , .03)
    lc_far  = params.get("lc_far" , .1 )

    # Outer channel vertices and sides
    p1 = geo.addPoint(0.0, 0.0, 0.0, lc_wall)
    p2 = geo.addPoint(L,   0.0, 0.0, lc_wall)
    p3 = geo.addPoint(L,   H,   0.0, lc_wall)
    p4 = geo.addPoint(0.0, H,   0.0, lc_wall)
    
    l_bot = geo.addLine(p1, p2)
    l_out = geo.addLine(p2, p3)
    l_top = geo.addLine(p3, p4)
    l_in  = geo.addLine(p4, p1)
    outer_loop = geo.addCurveLoop([l_bot, l_out, l_top, l_in])
    
    # Circular hole built from four 90-degree arcs around center point
    pc = geo.addPoint(cx, cy, 0.0, lc_far)
    pa = geo.addPoint(cx + r, cy,     0.0, lc_cyl)
    pb = geo.addPoint(cx,     cy + r, 0.0, lc_cyl)
    pd = geo.addPoint(cx - r, cy,     0.0, lc_cyl)
    pe = geo.addPoint(cx,     cy - r, 0.0, lc_cyl)
    
    a1 = geo.addCircleArc(pa, pc, pb)
    a2 = geo.addCircleArc(pb, pc, pd)
    a3 = geo.addCircleArc(pd, pc, pe)
    a4 = geo.addCircleArc(pe, pc, pa)
    hole_loop = geo.addCurveLoop([a1, a2, a3, a4])
    
    # Second loop in addPlaneSurface defines an interior hole
    surf = geo.addPlaneSurface([outer_loop, hole_loop])
    geo.synchronize()
    
    # Distance + Threshold field to refine smoothly around the cylinder boundary
    dist_f = gmsh.model.mesh.field.add("Distance")
    gmsh.model.mesh.field.setNumbers(dist_f, "CurvesList", [a1, a2, a3, a4])
    gmsh.model.mesh.field.setNumber(dist_f, "Sampling", 100)
    
    thresh_f = gmsh.model.mesh.field.add("Threshold")
    gmsh.model.mesh.field.setNumber(thresh_f, "InField", dist_f)
    gmsh.model.mesh.field.setNumber(thresh_f, "SizeMin", lc_cyl)
    gmsh.model.mesh.field.setNumber(thresh_f, "SizeMax", lc_far)
    gmsh.model.mesh.field.setNumber(thresh_f, "DistMin", 0.05)
    gmsh.model.mesh.field.setNumber(thresh_f, "DistMax", 0.75)
    gmsh.model.mesh.field.setAsBackgroundMesh(thresh_f)
    
    gmsh.option.setNumber("Mesh.Algorithm", 5)  # Delaunay
    
    # 3. Define Physical Labels
    region_vars = [[surf], [l_bot, l_top, a1, a2, a3, a4], [l_out], [l_in] ] # , [hole_loop]]
    region_dims = [2, 1, 1, 1]  # , 1]
    region_tags = [100, 10, 20, 30 ] # , 40]
    region_labels = ["domain", "walls", "outflow", "inflow"]  # , "cylinder"]
    
    for region_var, region_dim, region_tag, region_label in zip(
        region_vars, region_dims, region_tags, region_labels
    ):
        gmsh.model.addPhysicalGroup(region_dim, region_var, region_tag, region_label)
    
    gmsh.model.mesh.generate(2)
    
    # 3. Extract node coordinates and triangle connectivity (0-based indices)
    node_tags, coords, _ = gmsh.model.mesh.getNodes()
    coords = coords.reshape(-1, 3)
    pts = coords[:, :2]
    tag_to_idx = {tag: i for i, tag in enumerate(node_tags)}
    
    elem_types, _, elem_node_tags = gmsh.model.mesh.getElements(dim=2)
    tri_mask = elem_types == 2  # 2 = 3-node triangle in Gmsh
    print("tri_mask", tri_mask)
    tri_tags = elem_node_tags[list(elem_types).index(2)].reshape(-1, 3)  # [tri_mask].reshape(-1,3)   # [
    triangles = np.vectorize(tag_to_idx.get)(tri_tags)
    
    
    # Keep only node tags referenced by 2D triangles (drops unused/helper points like pc)
    used_node_tags = np.unique(tri_tags)
    
    node_tags, coords, _ = gmsh.model.mesh.getNodes()
    coords = coords.reshape(-1, 3)
    
    keep_mask = np.isin(node_tags, used_node_tags)
    node_tags = node_tags[keep_mask]
    coords = coords[keep_mask]
    pts = coords[:, :2]
    
    tag_to_idx = {tag: i for i, tag in enumerate(node_tags)}
    triangles = np.vectorize(tag_to_idx.get)(tri_tags)
    # ---
    
    physical_entities = {}
    for dim, tag in gmsh.model.getPhysicalGroups():
        name = gmsh.model.getPhysicalName(dim, tag)
        entity_nodes = gmsh.model.mesh.getNodesForPhysicalGroup(dim, tag)
        physical_entities[name] = {
            "node_ids": np.array([tag_to_idx[i] for i in entity_nodes[0]], dtype=int),
            "node_coords": entity_nodes[1].reshape(-1, 3)[:, :2],
        }

    gmsh.finalize()

    return coords, triangles, physical_entities

   
