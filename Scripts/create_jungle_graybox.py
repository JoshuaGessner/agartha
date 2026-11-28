"""Create the initial disposable-scale jungle test level, without overwriting it.

Run in Unreal Editor 5.8 using the PythonScript commandlet. Geometry is a
spatial sketch in centimeters, not final terrain, art, or gameplay.
"""

import unreal


LEVEL = "/Game/ForgottenPlaces/Maps/L_JungleGraybox"


def main():
    if unreal.EditorAssetLibrary.does_asset_exist(LEVEL):
        raise RuntimeError(f"Refusing to overwrite existing level: {LEVEL}")

    level_tools = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
    actors = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    cube = unreal.load_asset("/Engine/BasicShapes/Cube.Cube")
    if not cube:
        raise RuntimeError("Unreal's basic cube mesh is unavailable")
    if not level_tools.new_level(LEVEL):
        raise RuntimeError(f"Could not create level: {LEVEL}")

    def block(name, center_m, size_m):
        actor = actors.spawn_actor_from_class(
            unreal.StaticMeshActor,
            unreal.Vector(*(value * 100 for value in center_m)),
            unreal.Rotator(0, 0, 0),
        )
        if not actor:
            raise RuntimeError(f"Could not spawn {name}")
        actor.set_actor_label(name)
        actor.static_mesh_component.set_static_mesh(cube)
        actor.set_actor_scale3d(unreal.Vector(*size_m))

    # The engine cube is 1 m per side. All locations and dimensions below are
    # in meters; scale gives each cube its intended real-world dimensions.
    block("Ground_150m", (0, 0, -1), (150, 150, 2))
    block("Camp_Clearing", (-50, -30, 0.1), (20, 20, 0.2))
    block("Stream_Approximate", (0, -10, 0.15), (145, 5, 0.3))
    block("Rock_Escarpment", (35, 32, 5), (60, 15, 10))
    block("Ruin_Base", (35, 51, 0.3), (18, 14, 0.6))
    block("Ruin_Wall_West", (26, 51, 2.5), (0.6, 14, 5))
    block("Ruin_Wall_North", (35, 58, 2.5), (18, 0.6, 5))
    block("Underground_Entrance_Marker", (5, 38, 1.5), (4, 1, 3))
    start = actors.spawn_actor_from_class(
        unreal.PlayerStart, unreal.Vector(-5000, -3000, 150), unreal.Rotator(0, 0, 0)
    )
    if not start:
        raise RuntimeError("Could not spawn PlayerStart")
    start.set_actor_label("PlayerStart_Camp")

    if not level_tools.save_current_level():
        raise RuntimeError(f"Could not save level: {LEVEL}")
    unreal.log(f"JUNGLE_GRAYBOX_SAVED {LEVEL}")


main()
