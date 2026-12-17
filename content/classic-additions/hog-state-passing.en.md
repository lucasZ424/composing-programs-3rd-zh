### Optional Reading: Explicit State

[Hog Two Ways](https://composingprograms.com/3ed/dice-example) replaces the mutable dice functions of a Python Hog game with explicit state handling and state passing. In the preceding withdrawal example, the closure retains the balance between calls. In the explicit-state version of a die, the caller passes a state value and receives the next state along with the roll.
