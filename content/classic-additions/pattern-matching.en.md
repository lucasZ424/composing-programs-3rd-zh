## Structural Pattern Matching

A means of control in a programming language determines what expressions are evaluated and when. Defining and calling functions is the most common way to control the flow of execution of a program, and some sort of `if` statement or expression, called a _conditional_, is the second most common means of control. Gleam has the `case` expression, which matches the value of a header expression against patterns and evaluates to the value of one of several alternatives: the one for the first pattern that matches the value of the header expression.

The header can evaluate to any type of value, and the patterns can match specific values or alternatives. The `_` discard pattern matches any value. In this example, `"Few"` is returned for inputs 2, 3, and 4.

```gleam
pub fn describe_positive(n: Int) -> String {
  case n {
    1 -> "One"
    2 | 3 | 4 -> "Few"
    _ -> "Many"
  }
}
```

A guard is an `if` following a pattern that specifies a condition under which the pattern is matched. If a guard condition is not met, then evaluation continues to the next pattern in search of a match. For example, `"Negative"` is returned only for negative inputs even though the pattern `_` matches any number.

```gleam
pub fn describe(n: Int) -> String {
  case n {
    _ if n < 0 -> "Negative"
    0 -> "None"
    1 -> "One"
    2 | 3 | 4 -> "Few"
    _ -> "Many"
  }
}
```

The built-in `List` type in Gleam is a linked list of items that all have the same type. A list can be created using a list literal: an expression starting and ending with brackets that contains expressions. Two lists are equal if they have the same length and all corresponding elements are equal.

The items of a list cannot be accessed without first checking that they exist, typically using a `case` expression. The patterns of the `case` expression must together describe all possible lists. As a result, any program that attempts to access an item at a particular index must also describe what to do in the event that the list does not contain enough elements to have an item at that index.

List patterns use the same syntax as list literals. However, they have an opposite purpose: a list literal creates a list out of items and (optionally) the rest of the list, while a list pattern gives names to the items and (optionally) the rest of existing lists. In the `last_two` example below, `[a, b]` matches any list with exactly two items and gives the name `a` to the first item and `b` to the second. The pattern `[a]` matches lists with exactly one item and gives the name `a` to the first (and only) item. The pattern `[_, ..rest]` gives the name `rest` to the rest of the list following the first item, which is not named.

```gleam
/// Return the sum of the last two items of a list of integers.
/// If either of those items doesn't exist, use default in their place.
fn last_two(s: List(Int), default: Int) -> Int {
  case s {
    [a, b] -> a + b
    [a] -> a + default
    [] -> default + default
    [_, ..rest] -> last_two(rest, default)
  }
}
```
