# Godot 4 and GDScript

Read when the project has `project.godot`, `.gd` or `.tscn` files.

## House rules

- Type variables, parameters, returns and arrays. Cast with `as` and check for null.
- Parents call children; children emit signals. A child never reaches up with `get_parent()`.
- Reach nodes with `%UniqueName` or an `@export` reference, not long paths. Use groups for "all enemies".
- Rules and numbers live in `Resource` or `RefCounted` classes that run without a scene; nodes draw and pass on input.
- Few autoloads; each is a public API.

## Traps

- A shared `.tres` changes for everyone: `duplicate()` it before editing at run time.
- Loading `.tres` or `.res` saves from outside can run embedded scripts. Use JSON or `ConfigFile` for user saves.
- Movement in `_physics_process`, visuals in `_process`, multiplied by `delta` (but `move_and_slide` already uses it).
- After `await`, the node may be gone: check `is_instance_valid` and that it is still in the tree.
- `queue_free()` over `free()`. Changing physics state inside a physics signal needs `call_deferred`.
- Per-frame `get_node`, allocation or string building. Cache with `@onready`; measure with the profiler first.

## Tests

Test plain classes headless, using GUT or GdUnit4 as found; one scene test for wiring; seed random numbers; wait on signals with a timeout, not on wall time. Free created nodes and look for orphans.

## Checks

`godot --headless --path . --import`, then the test runner's headless command, plus `gdlint` and `gdformat --check` if present. A wrong exit code can hide failures, so read the summary line. Then play the changed scene once.
