## Reading a Gleam Function

Each Gleam function definition appears in a `.gleam` module file such as this [`examples.gleam`](https://composingprograms.com/3ed/examples/functional-programming/examples.gleam) which contains all of the examples from this section. Functions are introduced using `fn` and can be marked `pub` to indicate that they are _public_, which means that they can be imported by other modules. Comments in Gleam begin with `//` and docstrings for functions begin with `///`.

```gleam
/// Triple an integer
pub fn triple(x: Int) -> Int {
  3 * x
}
```

Unlike Python, there is no `return` keyword or equivalent statement. Instead, function bodies end with an expression that determines the return value.

**Blocks.** Gleam uses braces to create _blocks_ of code, which end in an expression that provides the value of the block.

[Try the examples in the Gleam Playground](https://playground.gleam.run/).
