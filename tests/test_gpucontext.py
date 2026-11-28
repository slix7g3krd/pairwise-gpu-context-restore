import pytest
import graphics.gpucontext as mod

CASES = [
    ("gct_context_generation", (1,)),
    ("gct_resource_rebuild_registry", (1,)),
    ("gct_shader_recompile", (1,)),
    ("gct_frame_boundary_restore", (1,)),
    ("gct_history_clear", (1,)),
    ("gct_coordinate_unify", (1,)),
    ("gct_context_restore_graph", (1,)),
    ("load_gpucontext", (1,)),
    ("restore_gpucontext", (1,)),
    ("submit_gpucontext", (1,)),
    ("validate_gpucontext", (1,)),
    ("metrics_gpucontext", (1,)),
    ("audit_gpucontext", (1,)),
    ("fallback_gpucontext", (1,)),
    ("determinism_gpucontext", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
