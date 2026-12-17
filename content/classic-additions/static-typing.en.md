## Static Typing, Inference, and Generics

As with Python type hints, each formal parameter and the return value can be annotated with a type. Specific types are always capitalized, and `Int` is Gleam’s built-in integer type.

Also unlike Python, this `triple` function can only be called on an `Int` value and must return an `Int`. A Gleam program cannot run without first confirming that all implicit and explicit type annotations are respected.

**Generic functions.** A lowercase type name is used to express that the same type appears multiple times in a function’s signature but can be any type, which makes the function generic. For example, this `twice` function can take any function that takes and returns the same type. The name `t` refers to that type each time it appears. It returns a value of that same type. It can be used on functions that take and return integers or strings.

```gleam
/// Call a function f twice on x.
fn twice(f: fn(t) -> t, x: t) -> t {
  f(f(x))
}

/// Echoes 12 and then "Hello!!", each after its line number.
pub fn test_twice() {
  let add_one = fn(x) { x + 1 }
  let exclaim = fn(x) { x <> "!" }

  echo twice(add_one, 10)
  echo twice(exclaim, "Hello")
}
```

> Editor’s note. The compiler infers the type of `x` in each anonymous function. Each occurrence of `t` must agree within a call to `twice`, so the function’s result must have its input type. Review [Python type hints](/en/2/1#addition-type-hints) for the contrast in enforcement.
