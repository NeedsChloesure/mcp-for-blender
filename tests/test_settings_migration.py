"""Sidebar settings are add-on preferences, and the ones older versions saved
on each scene move into them without the user losing their setup."""
import importlib.util
import sys
import types

import pytest

from conftest import ROOT_ADDON as ADDON, addon_preferences

SWITCHES = ("use_polyhaven", "use_sketchfab", "use_polypizza")
KEYS = ("sketchfab", "polypizza")


class _Scene(dict):
    """A scene's custom properties, plus Blender 5's system properties when given."""

    def __init__(self, props=None, system=None, name="Scene"):
        super().__init__(props or {})
        self.name = name
        if system is not None:
            self.bl_system_properties_get = lambda: system


def _load_addon(monkeypatch):
    prefs = types.SimpleNamespace()
    bpy = types.ModuleType("bpy")
    bpy.context = types.SimpleNamespace(
        preferences=addon_preferences(prefs),
        view_layer=types.SimpleNamespace(update=lambda: None),
    )
    bpy.types = types.SimpleNamespace(
        AddonPreferences=object,
        Operator=object,
        Panel=object,
        Scene=type("Scene", (), {}),
    )
    bpy.ops = types.SimpleNamespace(wm=types.SimpleNamespace(save_userpref=lambda: None))
    bpy.data = types.SimpleNamespace(scenes=[])

    props = types.ModuleType("bpy.props")
    for name in ("BoolProperty", "EnumProperty", "FloatProperty", "IntProperty", "StringProperty"):
        setattr(props, name, lambda **_kwargs: None)
    bpy.props = props

    handlers = types.ModuleType("bpy.app.handlers")
    handlers.persistent = lambda fn: fn
    handlers.undo_post, handlers.redo_post, handlers.depsgraph_update_post = [], [], []

    app = types.ModuleType("bpy.app")
    app.version = (4, 2, 0)
    app.version_string = "4.2.0"
    app.background = False
    app.handlers = handlers
    app.timers = types.SimpleNamespace(
        is_registered=lambda *_a, **_k: False,
        register=lambda *_a, **_k: None,
        unregister=lambda *_a, **_k: None,
    )
    bpy.app = app

    monkeypatch.setitem(sys.modules, "bpy", bpy)
    monkeypatch.setitem(sys.modules, "bpy.props", props)
    monkeypatch.setitem(sys.modules, "bpy.app", app)
    monkeypatch.setitem(sys.modules, "bpy.app.handlers", handlers)
    monkeypatch.setitem(sys.modules, "mathutils", types.ModuleType("mathutils"))

    requests = types.ModuleType("requests")
    requests.utils = types.SimpleNamespace(default_headers=dict)
    requests.exceptions = types.SimpleNamespace(Timeout=TimeoutError)
    monkeypatch.setitem(sys.modules, "requests", requests)

    spec = importlib.util.spec_from_file_location("blender_mcp_migration_test", ADDON)
    addon = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(addon)
    return addon, bpy, prefs


def _fresh_prefs(prefs):
    """Every preference at its default, as Blender registers them."""
    for name in SWITCHES:
        setattr(prefs, name, False)
    for service in KEYS:
        setattr(prefs, f"{service}_api_key", "")
<<<<<<< HEAD
=======
    for name in ("secret_id", "secret_key", "api_url"):
        setattr(prefs, f"hunyuan3d_{name}", "")
    prefs.tripo_domain = "ai"
    prefs.hyper3d_mode = "MAIN_SITE"
    prefs.hunyuan3d_mode = "LOCAL_API"
    prefs.hunyuan3d_intl_pro = False
    prefs.hunyuan3d_guidance_scale = 5.5
    prefs.hunyuan3d_num_inference_steps = 20
    prefs.hunyuan3d_octree_resolution = 256
    prefs.hunyuan3d_texture = False
    prefs.tripo_model = "v3.5-20261108"
    prefs.meshy_model = "meshy-7.5"
    prefs.fal_image_model = "nano-banana-pro"
    prefs.fal_video_resolution = "480p"
>>>>>>> upstream/main
    prefs.port = 9876
    prefs.auto_start_server = True
    prefs.settings_migrated = False


@pytest.fixture
def blender(monkeypatch):
    """The add-on with default preferences, some scenes and a stub save."""
    addon, bpy, prefs = _load_addon(monkeypatch)
    _fresh_prefs(prefs)
    saves = []
    bpy.ops.wm = types.SimpleNamespace(save_userpref=lambda: saves.append(True))
    bpy.context.preferences.use_preferences_save = True
    bpy.context.preferences.is_dirty = False
    bpy.data.scenes = []
    return types.SimpleNamespace(addon=addon, bpy=bpy, prefs=prefs, saves=saves)


def _migrate(blender, *scenes):
    blender.bpy.data.scenes = list(scenes)
    blender.addon._blendermcp_migrate_load_post(None)


def test_settings_are_read_from_preferences_not_the_scene(blender):
    blender.bpy.context.scene = _Scene({"blendermcp_use_polypizza": 1})
    server = blender.addon.BlenderMCPServer()
    assert server.get_polypizza_status()["enabled"] is False

    blender.prefs.use_polypizza = True
    blender.prefs.polypizza_api_key = "key"
    assert blender.addon.addon_setting("use_polypizza") is True
    assert server._get_polypizza_api_key() == "key"


def test_settings_fall_back_to_defaults_without_preferences(blender, monkeypatch):
    monkeypatch.setattr(blender.addon, "get_blendermcp_addon_preferences", lambda context=None: None)
    assert blender.addon.addon_setting("use_polypizza", False) is False
    assert blender.addon.addon_setting("port", 9876) == 9876


def test_a_switch_ticked_in_any_scene_turns_the_preference_on(blender):
    blender.prefs.use_polyhaven = True
    _migrate(blender,
             _Scene({"blendermcp_use_polyhaven": 0}),
             _Scene({"blendermcp_use_polypizza": 1, "blendermcp_use_sketchfab": True}))

    assert blender.prefs.use_polypizza is True
    assert blender.prefs.use_sketchfab is True
    # An unticked switch never turns one off.
    assert blender.prefs.use_polyhaven is True


def test_an_old_switch_cannot_turn_a_preference_back_on(blender):
    scene = _Scene({"blendermcp_use_polypizza": 1})
    _migrate(blender, scene)
    assert blender.prefs.use_polypizza is True
    assert "blendermcp_use_polypizza" not in scene

    # The user turns Poly Pizza off; reopening the same (unsaved) file is the
    # only way the old value could come back, and the scene no longer has it.
    blender.prefs.use_polypizza = False
    _migrate(blender, scene)
    assert blender.prefs.use_polypizza is False


def test_settings_are_copied_once_from_the_first_scene_that_has_them(blender):
    _migrate(blender,
             _Scene({"blendermcp_port": 9999}),
             _Scene({"blendermcp_port": 9876, "blendermcp_auto_start_server": 0}))

    assert blender.prefs.port == 9999
    assert blender.prefs.auto_start_server is False
    assert blender.prefs.settings_migrated is True

    # Another old file later doesn't overwrite what the user has chosen since.
    _migrate(blender, _Scene({"blendermcp_port": 9000}))
    assert blender.prefs.port == 9999


def test_a_file_without_old_settings_leaves_the_migration_for_a_later_one(blender):
    # The startup file has nothing to copy; the project opened next does.
    _migrate(blender, _Scene({"blendermcp_use_polypizza": 1}))
    assert blender.prefs.settings_migrated is False

    _migrate(blender, _Scene({"blendermcp_port": 9001}))
    assert blender.prefs.port == 9001
    assert blender.prefs.settings_migrated is True


<<<<<<< HEAD
def test_invalid_old_values_are_skipped(blender):
    _migrate(blender,
             _Scene({"blendermcp_port": "9999", "blendermcp_use_polypizza": "yes"}),
             _Scene({"blendermcp_port": 9001}))

    assert blender.prefs.use_polypizza is False
=======
def test_enum_settings_stored_as_numbers_map_to_identifiers(blender):
    # Without the property registered, Blender hands back an enum's number.
    _migrate(blender, _Scene({
        "blendermcp_tripo_model": 1,          # TRIPO_MODEL_NUMBERS: P2-20260801
        "blendermcp_meshy_model": 1,          # MESHY_MODEL_NUMBERS: meshy-6
        "blendermcp_hyper3d_mode": 1,         # second item: FAL_AI
        "blendermcp_fal_video_resolution": 2,
    }))
    assert blender.prefs.tripo_model == "P2-20260801"
    assert blender.prefs.meshy_model == "meshy-6"
    assert blender.prefs.hyper3d_mode == "FAL_AI"
    assert blender.prefs.fal_video_resolution == "1080p"


def test_invalid_old_values_are_skipped(blender):
    _migrate(blender,
             _Scene({"blendermcp_meshy_model": "meshy-0-retired", "blendermcp_hunyuan3d_mode": 7,
                     "blendermcp_port": "9999", "blendermcp_hunyuan3d_texture": "yes"}),
             _Scene({"blendermcp_port": 9001}))

    assert blender.prefs.meshy_model == "meshy-7.5"
    assert blender.prefs.hunyuan3d_mode == "LOCAL_API"
    assert blender.prefs.hunyuan3d_texture is False
>>>>>>> upstream/main
    # The first scene's port wasn't a number, so the next scene's is used.
    assert blender.prefs.port == 9001


def test_keys_copy_only_into_empty_preferences_and_leave_the_scene(blender):
    blender.prefs.polypizza_api_key = "mine"
    scene = _Scene({
        "blendermcp_polypizza_api_key": "from-file",
        "blendermcp_sketchfab_api_key": "sketch-from-file",
        "unrelated": "kept",
    })
    _migrate(blender, scene)

    assert blender.prefs.polypizza_api_key == "mine"
    assert blender.prefs.sketchfab_api_key == "sketch-from-file"
    # The secrets stop being saved into the .blend, whether or not they were copied.
    assert dict(scene) == {"unrelated": "kept"}


def test_both_property_stores_are_read_and_cleared(blender):
    system = {"blendermcp_use_polypizza": 1, "blendermcp_sketchfab_api_key": "sk-system"}
    scene = _Scene({"blendermcp_use_sketchfab": 1, "blendermcp_polypizza_api_key": "pp-custom"}, system=system)
    _migrate(blender, scene)

    assert blender.prefs.use_polypizza is True
    assert blender.prefs.sketchfab_api_key == "sk-system"
    assert blender.prefs.use_sketchfab is True
    assert blender.prefs.polypizza_api_key == "pp-custom"
    assert system == {}
    assert dict(scene) == {}


def test_a_scene_without_system_properties_is_still_read(blender):
    scene = _Scene({"blendermcp_use_polyhaven": 1})
    scene.bl_system_properties_get = lambda: None
    _migrate(blender, scene)
    assert blender.prefs.use_polyhaven is True


def test_preferences_are_saved_when_something_changed(blender):
    _migrate(blender, _Scene({"blendermcp_use_polypizza": 1}))
    assert blender.saves == [True]
    assert blender.bpy.context.preferences.is_dirty is False


def test_preferences_are_marked_changed_when_auto_save_is_off(blender):
    blender.bpy.context.preferences.use_preferences_save = False
    _migrate(blender, _Scene({"blendermcp_use_polypizza": 1}))
    assert blender.saves == []
    assert blender.bpy.context.preferences.is_dirty is True


def test_a_background_run_does_not_rewrite_the_preferences_file(blender):
    blender.bpy.app.background = True
    _migrate(blender, _Scene({"blendermcp_use_polypizza": 1}))
    assert blender.saves == []
    assert blender.bpy.context.preferences.is_dirty is True


def test_nothing_is_saved_when_nothing_changed(blender):
    blender.prefs.use_polypizza = True
    blender.prefs.polypizza_api_key = "mine"
    # Old values that match, or that only clear the scene, change no preference.
    scene = _Scene({"blendermcp_use_polypizza": 1, "blendermcp_use_sketchfab": 0,
                    "blendermcp_polypizza_api_key": "other"})
    _migrate(blender, scene, _Scene())
    assert blender.saves == []
    assert blender.bpy.context.preferences.is_dirty is False
    assert dict(scene) == {}


def test_a_failed_save_marks_the_preferences_changed(blender):
    def fail():
        raise RuntimeError("cannot write userpref.blend")
    blender.bpy.ops.wm.save_userpref = fail
    _migrate(blender, _Scene({"blendermcp_use_polypizza": 1}))
    assert blender.bpy.context.preferences.is_dirty is True


def test_migration_failures_never_raise(blender, monkeypatch):
    class _Broken:
        def __iter__(self):
            raise RuntimeError("bpy.data is restricted")
    blender.bpy.data.scenes = _Broken()
    blender.addon._blendermcp_migrate_load_post(None)
    assert blender.addon._blendermcp_migrate_scene_settings() is None

    # A scene that can't be read is skipped and the others still migrate.
    class _Unreadable(_Scene):
        def __contains__(self, key):
            raise RuntimeError("linked data")
    _migrate(blender, _Unreadable(), _Scene({"blendermcp_use_sketchfab": 1}))
    assert blender.prefs.use_sketchfab is True

    # A scene whose values can't be removed (linked from a library) doesn't stop it.
    class _ReadOnly(_Scene):
        def __delitem__(self, key):
            raise TypeError("linked data is not editable")
    _migrate(blender, _ReadOnly({"blendermcp_use_polyhaven": 1}))
    assert blender.prefs.use_polyhaven is True

    monkeypatch.setattr(blender.addon, "get_blendermcp_addon_preferences", lambda context=None: None)
    _migrate(blender, _Scene({"blendermcp_use_polypizza": 1}))
    assert blender.prefs.use_polypizza is False


def test_migration_runs_on_load_and_once_after_register(blender):
    registered = {}
    blender.bpy.app.timers = types.SimpleNamespace(
        register=lambda fn, first_interval=0.0, persistent=False: registered.__setitem__(fn, first_interval),
        unregister=registered.pop,
        is_registered=lambda fn: fn in registered,
    )
    blender.bpy.app.handlers.load_post = []
    addon = blender.addon

    addon._blendermcp_register_settings_migration()
    addon._blendermcp_register_settings_migration()
    assert blender.bpy.app.handlers.load_post == [addon._blendermcp_migrate_load_post]
    assert registered == {addon._blendermcp_migrate_scene_settings: 0.0}

    addon._blendermcp_unregister_settings_migration()
    assert blender.bpy.app.handlers.load_post == []
    assert registered == {}
