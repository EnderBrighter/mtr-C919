"""Compatibility entry point: inspect exported runtime geometry with culling."""
import pathlib,runpy
runpy.run_path(str(pathlib.Path(__file__).with_name('render_wing_obj_review.py')),run_name='__main__')
