# JavaScript — The Complete Reference

### Language core · data structures · asynchronous patterns · browser platform

**Edition 1.0 — December 2026**

This handbook is a working reference, not a tutorial. Each entry states **what a construct is**, **what it does**, and **how it behaves in real code** — including the traps. Skim the headings, jump to what you need, and keep it open while you build.

> **How to read it.** Part I is the language kernel (syntax, values, functions, objects). Part II is data and iteration. Part III is asynchrony and the platform. Part IV is craft: patterns, pitfalls, performance, and cheat sheets. Code comments show the value or output that a line produces.

---

## Contents

1. What JavaScript Is
2. Lexical Structure
3. Variables, Scope, and Hoisting
4. Types, Values, and Coercion
5. Operators
6. Control Flow
7. Functions
8. Objects, Prototypes, and Classes
9. Arrays
10. Strings
11. Numbers, Math, and BigInt
12. Dates and Time
13. Collections: Map, Set, and Weak Collections
14. Destructuring, Spread, and Rest
15. Iteration Protocols and Generators
16. Errors and Error Handling
17. Asynchronous JavaScript
18. Modules
19. Regular Expressions
20. The Browser: DOM, Events, and Web APIs
21. Advanced Language Features
22. Patterns and Architecture
23. Pitfalls and Performance
24. Cheat Sheets
25. Glossary and Further Reading

---

# Part I — The Language Kernel

## 1. What JavaScript Is

JavaScript is an implementation of the **ECMAScript** specification. The spec defines the language (syntax, types, semantics); each engine adds a host environment: the browser provides the DOM, `fetch`, and storage; Node.js provides files, sockets, and processes. The same language runs in wildly different containers.

| Layer | What it is | Examples |
| --- | --- | --- |
| ECMAScript (ES) | The standardized language. Yearly editions since ES2015. | `let`, classes, `Promise`, `?.` |
| Engine | Parses and executes JS; JIT-compiles hot code. | V8 (Chrome, Node), SpiderMonkey (Firefox), JavaScriptCore (Safari) |
| Runtime | Engine + host APIs + module loader + event loop. | Browsers, Node.js, Deno, Bun, Electron |
| Host API | Platform objects, not part of ECMAScript. | `document`, `fetch`, `localStorage`, `fs` |

Two properties shape everything else:

- **Single-threaded per realm.** One call stack executes one thing at a time. Concurrency comes from the event loop offloading I/O and scheduling callbacks — not from parallel JS.
- **Dynamic and garbage-collected.** Types live on values, not variables; objects are reclaimed automatically; closures keep data alive as long as something references it.

```js
// Same language, three hosts
document.title;                  // browser: string
process.version;                 // Node.js: string
Bun.version;                     // Bun: string
```

> **Mental model.** Think of a JS program as a stack of synchronous work plus two queues — microtasks (promises) and tasks (timers, I/O) — drained by the event loop, with rendering interleaved. Section 17 makes this concrete.

---

## 2. Lexical Structure

The rules for how source text becomes tokens. Small section, large consequences.

### 2.1 Identifiers and naming

Identifiers start with a letter, `_`, `$`, or a Unicode letter; they may contain digits. Conventions: `camelCase` for variables and functions, `PascalCase` for classes and constructors, `UPPER_SNAKE_CASE` for true constants, `#private` for class-private state.

```js
const $el = document.querySelector("#app"); // $ is legal
const _cache = new Map();                   // leading _ signals "internal"
const MAX_RETRIES = 3;                       // constant by convention
```

### 2.2 Comments

```js
// Single line
/* Block comment
   spanning lines */
/** JSDoc — tooling reads @param, @returns, @throws */
```

### 2.3 Statements, semicolons, and ASI

JavaScript inserts semicolons automatically at line breaks in some situations (**Automatic Semicolon Insertion**). It only inserts when the next token cannot continue the current statement, which produces famous surprises.

```js
// The two classic ASI hazards
function getValue() {
  return
    { ok: true };   // ASI inserts after `return`; returns undefined
}

const a = 1
const b = 2
[1, 2, 3].forEach(console.log) // parsed as 2[1,2,3] -> runtime error

// Fix: write semicolons, and never start a line with ( [ ` + - /
const c = 1;
const d = 2;
[1, 2, 3].forEach(console.log);
```

> **Rule of thumb.** Always terminate statements with `;`. Do not rely on ASI, even though it is well-defined.

### 2.4 Literals at a glance

| Literal | Example | Notes |
| --- | --- | --- |
| Number | `42`, `3.14`, `1e6`, `0xff`, `0b1010`, `1_000_000` | One numeric type: IEEE-754 double |
| BigInt | `42n` | Arbitrary precision; cannot mix with Number |
| String | `'a'`, `"a"`, `` `a` `` | Single, double, and template quotes |
| Template | `` `Hi ${name}` `` | Interpolation and multi-line |
| Boolean | `true`, `false` | |
| Nullish | `null`, `undefined` | Different meanings; see §4 |
| Object | `{ a: 1 }` | Property map with a prototype |
| Array | `[1, 2, 3]` | Indexed, ordered, mutable |
| RegExp | `/ab+c/gi` | Or `new RegExp("ab+c", "gi")` |
| Function | `x => x * 2` | Functions are values |

### 2.5 Strict mode

Modules and class bodies are strict by default. Classic scripts opt in with `"use strict";` at the top. Strict mode turns silent mistakes into errors: assignment to undeclared variables throws, `this` is `undefined` in plain calls, duplicate parameters and octal literals are rejected, and `delete` on variables fails.

```js
"use strict";
undeclared = 1;   // ReferenceError instead of creating a global
```

---

## 3. Variables, Scope, and Hoisting

Three declarations with different lifetimes, scopes, and initialization rules.

| Feature | `var` | `let` | `const` |
| --- | --- | --- | --- |
| Scope | Function (or global) | Block | Block |
| Hoisted | Yes, initialized to `undefined` | Yes, but in **TDZ** | Yes, but in **TDZ** |
| Re-declare in same scope | Allowed | SyntaxError | SyntaxError |
| Re-assign | Allowed | Allowed | SyntaxError |
| Must initialize | No | No | Yes |

```js
console.log(a); // undefined — var hoisted and initialized
var a = 1;

console.log(b); // ReferenceError — TDZ: `b` exists but is uninitialized
let b = 2;

const c = 3;
// c = 4;       // TypeError: Assignment to constant variable
```

**`const` freezes the binding, not the value.** The reference cannot change; the object can.

```js
const user = { name: "Ada" };
user.name = "Grace";     // fine
// user = {};            // TypeError
Object.freeze(user);     // now properties are read-only (shallow)
```

### 3.1 Block scope and shadowing

`let`/`const` are confined to `{ }`, including `if`, `for`, and `try` blocks. A nested declaration shadows the outer one; the outer is untouched after the block ends.

```js
let status = "outer";
{
  let status = "inner";   // separate binding
  console.log(status);    // "inner"
}
console.log(status);      // "outer"
```

### 3.2 The global object

In browsers, top-level `var` and function declarations become properties of `window`; top-level `let`/`const` do not. In modules, nothing leaks to the global object. Use `globalThis` to reach the global object portably.

```js
globalThis === window;   // true in a browser
globalThis === global;   // true in Node.js
```

> **Default choice.** `const` unless reassignment is genuinely needed, then `let`. Avoid `var` in new code; it exists for legacy compatibility, and its function-scoping causes bugs in loops and closures.

---

## 4. Types, Values, and Coercion

JavaScript has **eight** types: seven primitives and one object type.

| Type | `typeof` result | Example | Notes |
| --- | --- | --- | --- |
| Undefined | `"undefined"` | `undefined` | Absence of a value |
| Null | `"object"` | `null` | Deliberate emptiness; historical bug |
| Boolean | `"boolean"` | `true` | |
| Number | `"number"` | `3.14`, `NaN`, `Infinity` | Always a double |
| BigInt | `"bigint"` | `10n` | Arbitrary precision |
| String | `"string"` | `"hi"` | Immutable UTF-16 sequence |
| Symbol | `"symbol"` | `Symbol("id")` | Unique property key |
| Object | `"object"` / `"function"` | `{}`, `[]`, `() => {}` | Everything else |

```js
typeof null;              // "object"   (legacy bug; use value === null)
typeof [];                // "object"   (use Array.isArray)
typeof function () {};    // "function" (callable objects)
typeof undeclaredName;    // "undefined" — typeof is safe on undeclared names
```

### 4.1 Primitives vs objects

Primitives are immutable and compared by value. Objects are mutable and compared by reference. Primitives have no methods, but JavaScript temporarily wraps them in objects (`String`, `Number`, `Boolean`) so `"abc".toUpperCase()` works.

```js
"abc" === "abc";              // true  — value equality
{} === {};                    // false — distinct references
const x = {};
const y = x;
x === y;                      // true  — same reference
```

### 4.2 Truthiness

Exactly **eight** values are falsy. Everything else — including `[]`, `{}`, `"0"`, and `" "` — is truthy.

| Falsy value | Why it matters |
| --- | --- |
| `false` | |
| `0`, `-0`, `0n` | Zero of every numeric kind |
| `""` | Empty string only; `" "` is truthy |
| `null` | |
| `undefined` | |
| `NaN` | Not a number, and falsy |

```js
if ([]) console.log("runs");        // arrays are truthy
if ("0") console.log("runs");       // non-empty strings are truthy
if (NaN) console.log("never");      // NaN is falsy
```

### 4.3 Coercion rules

Coercion is automatic conversion performed by operators. The three abstract operations are **ToBoolean**, **ToNumber**, and **ToString**, applied differently by each operator.

```js
1 + "2";        // "12"    — + prefers string concatenation if either side is a string
"3" * "4";      // 12      — other arithmetic operators prefer numbers
true + 1;       // 2       — true -> 1
[] + [];        // ""      — arrays stringify to ""
[] + {};        // "[object Object]"
null + 1;       // 1       — null -> 0
undefined + 1;  // NaN     — undefined -> NaN
+"42";          // 42      — unary plus is an explicit numeric cast
!!"";           // false   — double negation is an explicit boolean cast
```

### 4.4 Equality: `==`, `===`, `Object.is`

- `===` (strict): no coercion. Different types are never equal.
- `==` (loose): coerces to a common type first. Rules are intricate; avoid it.
- `Object.is`: like `===` but treats `NaN` as equal to itself and distinguishes `-0` from `0`.

```js
"1" == 1;             // true
"1" === 1;            // false
null == undefined;    // true   — the one useful loose comparison
null === undefined;   // false
NaN === NaN;          // false
Object.is(NaN, NaN);  // true
Object.is(0, -0);     // false
```

> **Rule.** Use `===` everywhere, with a single exception: `value == null` is a concise test for “null or undefined”. Use `Object.is` when `NaN` or signed zero matters.

### 4.5 `NaN` and numeric edge cases

`NaN` means “not a representable number”. It propagates through arithmetic and is the only value not equal to itself. Test with `Number.isNaN`, not global `isNaN` (which coerces first).

```js
Number.isNaN("abc");  // false — it is a string, not NaN
isNaN("abc");         // true  — coerced to NaN first
Number.isFinite("5"); // false — no coercion
```

---

## 5. Operators

### 5.1 Arithmetic

| Operator | Meaning | Example | Result |
| --- | --- | --- | --- |
| `+` | Add or concatenate | `1 + 2` | `3` |
| `-` | Subtract | `5 - 2` | `3` |
| `*` | Multiply | `3 * 4` | `12` |
| `/` | Divide | `7 / 2` | `3.5` |
| `%` | Remainder | `7 % 3` | `1` |
| `**` | Exponent | `2 ** 10` | `1024` |
| `++` / `--` | Increment / decrement | `x++` | Returns old value; prefix returns new |

```js
let i = 0;
console.log(i++);   // 0, then i is 1
console.log(++i);   // 2, then i is 2
```

### 5.2 Assignment

| Operator | Equivalent | Notes |
| --- | --- | --- |
| `x = y` | | |
| `x += y` | `x = x + y` | Works for strings too |
| `x **= y` | `x = x ** y` | |
| `x ??= y` | `x ?? (x = y)` | Assign only if nullish |
| `x \|\|= y` | `x \|\| (x = y)` | Assign only if falsy |
| `x &&= y` | `x && (x = y)` | Assign only if truthy |

```js
let opts = {};
opts.retries ??= 3;      // 3  — null/undefined only
opts.retries ??= 9;      // 3  — unchanged
opts.debug ||= true;     // true
```

### 5.3 Comparison and logic

| Operator | Meaning | Note |
| --- | --- | --- |
| `==` / `!=` | Loose equality | Coerces; avoid |
| `===` / `!==` | Strict equality | Default choice |
| `>`, `>=`, `<`, `<=` | Relational | Coerce to numbers or strings |
| `&&` | Logical AND | Returns an operand, not a boolean |
| `\|\|` | Logical OR | Returns an operand |
| `??` | Nullish coalescing | Only `null`/`undefined` trigger the fallback |
| `!` | Logical NOT | Always boolean |

```js
const name = input && input.name;   // "" if input is falsy
const port = config.port ?? 3000;   // 0 stays 0 — good
const port2 = config.port || 3000;  // 0 becomes 3000 — usually wrong
```

**Short-circuiting** means the right side is not evaluated at all when the result is already determined. This powers conditional calls: `isReady && start()`.

### 5.4 Optional chaining and nullish access

`?.` stops evaluation and yields `undefined` when the base is `null` or `undefined`. It short-circuits the entire chain.

```js
user?.profile?.address?.city;      // undefined instead of TypeError
user?.getName?.();                  // call only if the method exists
arr?.[0];                           // computed access
```

### 5.5 Bitwise, ternary, and miscellaneous

| Operator | Meaning | Example |
| --- | --- | --- |
| `&` `\|` `^` `~` | AND / OR / XOR / NOT (32-bit ints) | `5 & 3` → `1` |
| `<<` `>>` `>>>` | Shifts (signed / unsigned) | `1 << 4` → `16` |
| `cond ? a : b` | Ternary | `x > 0 ? "pos" : "neg"` |
| `typeof` | Type string | `typeof 1` |
| `instanceof` | Prototype check | `[] instanceof Array` |
| `in` | Property existence | `"a" in { a: 1 }` |
| `delete` | Remove property | `delete obj.a` |
| `void` | Evaluate, return `undefined` | `void 0` |
| `,` | Evaluate both, return last | `(a(), b())` |
| `...` | Spread / rest | `[...arr]` |

### 5.6 Precedence (highest to lowest, condensed)

`()` and member access → `new` → postfix `++/--` → `!` `~` `+` `-` `typeof` `void` `delete` `await` → `**` → `*` `/` `%` → `+` `-` → shifts → relational / `in` / `instanceof` → `===` `!==` → `&` → `^` → `|` → `&&` → `||` and `??` (same level; mixing requires parentheses) → ternary → assignment → comma.

> **Practical advice.** Parenthesize mixed `??` with `||`/`&&` (it is a syntax error without parens) and any expression whose intent is not obvious at a glance.

---

## 6. Control Flow

### 6.1 Conditionals

```js
if (score >= 90) {
  grade = "A";
} else if (score >= 80) {
  grade = "B";
} else {
  grade = "C";
}

// Ternary: choose a value, not a statement
const label = count === 1 ? "item" : "items";
```

Use **guard clauses** to keep the happy path flat:

```js
function charge(order) {
  if (!order) return;
  if (order.paid) return;
  if (order.total <= 0) return;
  // main path at indentation level one
}
```

### 6.2 `switch`

`switch` compares with **strict equality** and falls through unless you `break` or `return`. Cases may be expressions. Grouping cases shares one block.

```js
switch (status) {
  case "loading":
  case "idle":
    renderSkeleton();
    break;
  case "error":
    renderError();
    break;
  default:
    renderData();
}
```

> `switch (true)` enables range matching, but `if/else` is usually clearer. For mapping values to results, an object lookup or `Map` avoids fallthrough entirely.

### 6.3 Loops

| Loop | Use when | Notes |
| --- | --- | --- |
| `for (init; test; step)` | You need an index or precise control | Most explicit |
| `for...of` | Iterating iterables (arrays, strings, Map, Set) | Cleanest; supports `break` |
| `for...in` | Enumerating object keys | Includes inherited enumerable keys; avoid for arrays |
| `while` | Unknown iteration count | Test before body |
| `do...while` | Body must run at least once | Test after body |

```js
for (let i = 0; i < 3; i++) console.log(i);        // 0 1 2
for (const ch of "héllo") console.log(ch);          // Unicode code points
for (const [key, value] of Object.entries(obj)) {}  // own enumerable pairs
for (const key in obj) if (Object.hasOwn(obj, key)) {} // own keys only
```

`for...of` reads **values**; `for...in` reads **keys** (including inherited ones). For arrays, prefer `for...of`, `map`, or `forEach`.

### 6.4 `break`, `continue`, and labels

`break` exits the nearest loop or `switch`; `continue` skips to the next iteration. Labels let you target an outer loop.

```js
outer: for (let i = 0; i < 3; i++) {
  for (let j = 0; j < 3; j++) {
    if (j === 1) continue outer;  // skip rest of inner, continue outer
    if (i === 2) break outer;     // exit both loops
  }
}
```

Labels are rarely needed; when you reach for one, consider extracting a function that returns early instead.

## 7. Functions

Functions are first-class values: they can be stored, passed, returned, and created at runtime. They carry a `[[Call]]` behavior, a prototype, and (except arrows) their own `this`.

### 7.1 Forms

| Form | Syntax | Hoisted | Own `this` | Usable with `new` |
| --- | --- | --- | --- | --- |
| Declaration | `function f() {}` | Yes, fully | Yes | Yes |
| Expression | `const f = function () {};` | No | Yes | Yes |
| Named expression | `const f = function g() {};` | No | Yes | Yes |
| Arrow | `const f = () => {};` | No | **No** (lexical) | No |
| Method | `{ f() {} }` | n/a | Yes | No |
| Generator | `function* g() {}` | Yes | Yes | No |
| Async | `async function f() {}` | Yes | Yes | No |

```js
sayHi();                  // works — declaration is hoisted
function sayHi() { console.log("hi"); }

// greet();               // ReferenceError — expression is not hoisted
const greet = function () { console.log("hello"); };
```

### 7.2 Parameters

Defaults are evaluated **per call**, left to right, and may reference earlier parameters. Rest collects the remainder into a real array. Destructuring makes object options readable.

```js
function createUser(name, role = "viewer", ...tags) {
  return { name, role, tags };
}
createUser("Ada");                      // { name: "Ada", role: "viewer", tags: [] }
createUser("Ada", "admin", "a", "b");   // tags: ["a", "b"]

function connect({ host = "localhost", port = 5432 } = {}) {}
connect({ port: 6000 });

// Defaults only apply to undefined, never to null
function f(x = 10) { return x; }
f(null);   // null
```

`arguments` is an array-like object available in non-arrow functions; prefer rest parameters, which are real arrays and work with arrows.

```js
function sum() { return [...arguments].reduce((a, b) => a + b, 0); }
const sum2 = (...nums) => nums.reduce((a, b) => a + b, 0);
```

### 7.3 `this` — the five binding rules

`this` is determined by **how a function is called**, not where it is defined. Arrow functions are the exception: they capture `this` lexically from the enclosing scope.

| Call form | What `this` is |
| --- | --- |
| `obj.method()` | `obj` |
| `fn()` (strict / module) | `undefined` |
| `fn()` (sloppy script) | the global object |
| `fn.call(ctx)` / `fn.apply(ctx, args)` | `ctx` |
| `new Fn()` | the newly created instance |
| Arrow function | `this` of the enclosing scope (fixed) |

```js
const timer = {
  seconds: 0,
  start() {
    setInterval(function () {
      this.seconds++;          // `this` is undefined/global — bug
    }, 1000);
    setInterval(() => {
      this.seconds++;          // arrow inherits timer — correct
    }, 1000);
  },
};
```

**Losing `this`** is the most common error: passing a method as a callback detaches it from its object.

```js
const user = {
  name: "Ada",
  greet() { return this.name; },
};
const g = user.greet;
g();                          // TypeError in strict mode (this undefined)
const bound = user.greet.bind(user);
bound();                      // "Ada"
```

### 7.4 Closures

A closure is a function plus the lexical environment it was created in. Inner functions keep outer variables alive and private.

```js
function counter() {
  let count = 0;                 // private state
  return {
    inc: () => ++count,
    get value() { return count; },
  };
}
const c = counter();
c.inc(); c.inc();
c.value;                         // 2
```

Closures power modules, memoization, partial application, and event handlers. They also hold memory: a closure referencing a large object keeps it alive as long as the closure is reachable.

**The loop pitfall.** `var` shares one binding across iterations; `let` creates a fresh binding per iteration.

```js
for (var i = 0; i < 3; i++) setTimeout(() => console.log(i)); // 3 3 3
for (let i = 0; i < 3; i++) setTimeout(() => console.log(i)); // 0 1 2
```

### 7.5 `call`, `apply`, and `bind`

```js
function introduce(greeting, punctuation) {
  return `${greeting}, ${this.name}${punctuation}`;
}
const ada = { name: "Ada" };

introduce.call(ada, "Hello", "!");      // "Hello, Ada!"
introduce.apply(ada, ["Hi", "."]);      // "Hi, Ada."
const bound = introduce.bind(ada, "Hey"); // partial application
bound("?");                             // "Hey, Ada?"
```

`bind` also fixes arguments permanently and is the standard fix for callback `this`.

### 7.6 Higher-order functions and composition

A higher-order function takes or returns a function. Composition builds pipelines from small units.

```js
const pipe = (...fns) => (x) => fns.reduce((v, f) => f(v), x);
const double = (n) => n * 2;
const inc = (n) => n + 1;

const compute = pipe(double, inc, Math.sqrt);
compute(4);                 // sqrt(4*2+1) = 3

const once = (fn) => {
  let called = false, result;
  return (...args) => (called ? result : ((called = true), (result = fn(...args))));
};
```

**Currying** turns `f(a, b)` into `f(a)(b)`. **Partial application** fixes some arguments now. **Memoization** caches results by key.

```js
const memoize = (fn) => {
  const cache = new Map();
  return (key, ...rest) => {
    if (!cache.has(key)) cache.set(key, fn(key, ...rest));
    return cache.get(key);
  };
};

const slowSquare = (n) => { for (let i = 0; i < 1e7; i++); return n * n; };
const fastSquare = memoize(slowSquare);
```

### 7.7 Debounce and throttle

Both limit how often a function runs; they differ in shape. **Debounce** waits for quiet. **Throttle** guarantees a maximum rate.

```js
function debounce(fn, wait = 300) {
  let t;
  return (...args) => {
    clearTimeout(t);
    t = setTimeout(() => fn(...args), wait);
  };
}

function throttle(fn, interval = 200) {
  let last = 0, timer;
  return (...args) => {
    const now = Date.now();
    const remaining = interval - (now - last);
    if (remaining <= 0) {
      clearTimeout(timer);
      last = now;
      fn(...args);
    } else if (!timer) {
      timer = setTimeout(() => {
        last = Date.now();
        timer = null;
        fn(...args);
      }, remaining);
    }
  };
}
```

### 7.8 Recursion and tail calls

A recursive function calls itself on a smaller input; every call needs a base case. JavaScript engines do **not** reliably optimize tail calls, so deep recursion can overflow the stack — convert to a loop or an explicit stack when depth is unbounded.

```js
const factorial = (n) => (n <= 1 ? 1 : n * factorial(n - 1));
const flatten = (arr) =>
  arr.reduce((acc, v) => acc.concat(Array.isArray(v) ? flatten(v) : v), []);
```

---

## 8. Objects, Prototypes, and Classes

An object is a mutable collection of key–value pairs with a prototype link. Keys are strings or symbols; values are anything.

### 8.1 Creating and using objects

```js
const name = "Ada";
const user = {
  name,                              // shorthand property
  ["role" + "Name"]: "admin",        // computed key
  greet() { return `Hi ${this.name}`; },  // method shorthand
  get label() { return this.name.toUpperCase(); },  // getter
  set label(v) { this.name = v; },                  // setter
};

user.name;              // "Ada"    — dot access
user["name"];           // "Ada"    — bracket access, any expression
user?.email;            // undefined
```

Reading a missing property yields `undefined`; reading a property of `undefined` throws. `in` checks the prototype chain; `Object.hasOwn` checks only own properties.

```js
"toString" in {};               // true  — inherited
Object.hasOwn({}, "toString");  // false
```

### 8.2 Property descriptors

Every property has flags: `writable`, `enumerable`, `configurable`. Object literal properties are all `true`.

```js
const obj = {};
Object.defineProperty(obj, "id", {
  value: 42,
  writable: false,
  enumerable: false,
  configurable: false,
});
obj.id = 99;            // silently ignored (throws in strict mode)
Object.keys(obj);       // [] — non-enumerable
```

| Operation | Prevents adding | Prevents deleting | Prevents changing values |
| --- | --- | --- | --- |
| `Object.preventExtensions` | Yes | No | No |
| `Object.seal` | Yes | Yes | No |
| `Object.freeze` | Yes | Yes | Yes |

All three are **shallow**. Deep-freeze requires a recursive walk.

### 8.3 `Object` static methods

| Method | Purpose | Example |
| --- | --- | --- |
| `Object.keys/values/entries` | Own enumerable data | `Object.entries({a:1})` → `[["a",1]]` |
| `Object.fromEntries` | Pairs → object | `Object.fromEntries([["a",1]])` |
| `Object.assign` | Shallow merge into target | `Object.assign({}, a, b)` |
| `Object.create(proto)` | New object with given prototype | `Object.create(null)` |
| `Object.getPrototypeOf` | Read prototype | |
| `Object.hasOwn` | Own-property test | |
| `Object.freeze/seal` | Immutability levels | |
| `Object.groupBy` | Group into object | `Object.groupBy(items, x => x.type)` |
| `Object.getOwnPropertyNames` | Includes non-enumerable | |

```js
const merged = { ...defaults, ...overrides };   // spread: shallow, own enumerable
const clone = structuredClone(original);        // deep clone (see §13.4)
```

> Spread and `Object.assign` copy **references** for nested objects. Mutating `merged.nested` also mutates the source.

### 8.4 Prototypes and inheritance

Each object has an internal `[[Prototype]]` link. Property lookup walks that chain until it finds the key or reaches `null`. `Object.create` builds a chain explicitly.

```js
const animal = { speak() { return `${this.name} speaks`; } };
const dog = Object.create(animal);
dog.name = "Rex";
dog.speak();                       // "Rex speaks" — inherited method
Object.getPrototypeOf(dog) === animal;  // true
```

`obj.__proto__` is a legacy accessor; prefer `Object.getPrototypeOf` / `Object.setPrototypeOf` (the latter is slow and should be avoided after creation).

### 8.5 Class syntax

Classes are prototypes with cleaner syntax: strict by default, non-enumerable methods, and a constructor that must be called with `new`.

```js
class Animal {
  #energy = 100;                    // private field
  static count = 0;                 // static field
  static { Animal.count = 0; }      // static initialization block

  constructor(name) {
    this.name = name;
    Animal.count++;
  }

  speak() { return `${this.name} makes a sound`; }
  get energy() { return this.#energy; }
  set energy(v) { this.#energy = Math.max(0, Math.min(100, v)); }
  static isAnimal(x) { return x instanceof Animal; }

  hasEnergy() { return #energy in this; }   // private brand check
}

class Dog extends Animal {
  constructor(name, breed) {
    super(name);                    // must run before using `this`
    this.breed = breed;
  }
  speak() { return `${super.speak()} — woof`; }
}

const rex = new Dog("Rex", "Lab");
rex.speak();            // "Rex makes a sound — woof"
rex.energy;             // 100
Animal.isAnimal(rex);   // true
```

Key facts:

- **Private fields** (`#x`) are truly inaccessible outside the class body; `#x in obj` tests presence.
- **Static** members belong to the class, not instances.
- **`super`** calls the parent constructor or method; it is only valid in derived classes and object methods.
- **Class fields** are initialized per instance, in declaration order, before the constructor body (after `super` in derived classes).
- **`instanceof`** checks the prototype chain; it fails across realms (iframes) and for objects created with `Object.create(null)`.

### 8.6 Composition over inheritance

Inheritance couples classes; composition assembles behavior. Prefer small objects and functions combined explicitly.

```js
const canFly = (state) => ({ fly: () => `${state.name} flies` });
const canSwim = (state) => ({ swim: () => `${state.name} swims` });

const duck = { name: "Duck", ...canFly({ name: "Duck" }), ...canSwim({ name: "Duck" }) };
duck.fly();    // "Duck flies"
```

### 8.7 Property order

`Object.keys` returns integer-like keys in ascending numeric order first, then string keys in insertion order, then symbols in insertion order. Do not rely on object order for logic; use a `Map` when order is a requirement.

---

## 9. Arrays

Arrays are objects with numeric indices, a `length` property, and `Array.prototype`. They are dynamic, can be sparse, and are optimized for packed, same-type elements.

### 9.1 Creation

```js
const a = [1, 2, 3];
const b = new Array(3);          // [ <3 empty items> ] — length, not values
const c = Array.of(3);           // [3]
const d = Array.from("abc");     // ["a","b","c"]
const e = Array.from({ length: 3 }, (_, i) => i * 2); // [0,2,4]
const f = [...new Set([1, 1, 2])]; // [1,2]
Array.isArray(a);                 // true — use this, not typeof
```

`new Array(n)` creates holes; methods like `map` and `forEach` skip them. `Array.from({length: n})` creates real `undefined` slots and is safer for initialization.

### 9.2 Mutating vs non-mutating

| Mutates the array | Returns a new array |
| --- | --- |
| `push`, `pop`, `shift`, `unshift` | `slice`, `concat`, `flat`, `flatMap` |
| `splice`, `sort`, `reverse`, `fill`, `copyWithin` | `map`, `filter`, `toSorted`, `toReversed`, `toSpliced`, `with` |

The `to*` methods (ES2023) are the immutable counterparts of the classic mutators — useful in React-style state updates and anywhere shared arrays must not be changed.

### 9.3 Core methods

| Method | What it does | Example → result |
| --- | --- | --- |
| `push(...items)` | Append; returns new length | `[1].push(2)` → `2` |
| `pop()` | Remove and return last | `[1,2].pop()` → `2` |
| `shift()` | Remove and return first | `[1,2].shift()` → `1` |
| `unshift(...items)` | Prepend; returns new length | `[2].unshift(1)` → `2` |
| `splice(start, n, ...items)` | Remove/insert in place; returns removed | `[1,2,3].splice(1,1,9)` → `[2]`, array `[1,9,3]` |
| `slice(start, end)` | Copy a range; negatives count from end | `[1,2,3].slice(-2)` → `[2,3]` |
| `concat(...arrs)` | Concatenate, one level deep | `[1].concat([2],[3])` → `[1,2,3]` |
| `join(sep)` | Join into a string | `[1,2].join("-")` → `"1-2"` |
| `indexOf(x)` / `lastIndexOf(x)` | Position or `-1` | |
| `includes(x)` | Boolean membership (handles `NaN`) | `[NaN].includes(NaN)` → `true` |
| `at(i)` | Index, negatives from end | `[1,2,3].at(-1)` → `3` |
| `find(fn)` / `findIndex(fn)` | First match / its index | |
| `findLast(fn)` / `findLastIndex(fn)` | Last match / its index | |
| `filter(fn)` | Keep items where `fn` is truthy | `[1,2,3].filter(n => n>1)` → `[2,3]` |
| `map(fn)` | Transform each item | `[1,2].map(n => n*2)` → `[2,4]` |
| `flatMap(fn)` | Map, then flatten one level | `[[1],[2]].flatMap(x => x)` → `[1,2]` |
| `forEach(fn)` | Run side effects; returns `undefined` | Cannot `break` |
| `reduce(fn, init)` | Fold to a single value | See below |
| `some(fn)` / `every(fn)` | Any / all satisfy predicate | Short-circuits |
| `sort(cmp)` | Sort in place (default: string order) | |
| `toSorted(cmp)` | Sorted copy | ES2023 |
| `reverse()` / `toReversed()` | Reverse in place / copy | |
| `flat(depth)` | Flatten nested arrays | `[1,[2,[3]]].flat(Infinity)` |
| `fill(value, s, e)` | Fill in place | `Array(3).fill(0)` |
| `copyWithin(target, s, e)` | Copy a slice within itself | |
| `with(index, value)` | Copy with one slot replaced | `[1,2].with(0,9)` → `[9,2]` |
| `keys()` / `values()` / `entries()` | Iterators | |

### 9.4 `reduce` — the general tool

`reduce` walks the array carrying an accumulator. Supplying an initial value is almost always correct; without it, an empty array throws and the first element becomes the seed.

```js
[1, 2, 3].reduce((sum, n) => sum + n, 0);          // 6
["a","b","a"].reduce((acc, s) => {
  acc[s] = (acc[s] || 0) + 1;
  return acc;
}, {});                                            // { a: 2, b: 1 }
[[1,2],[3,4]].reduce((acc, a) => acc.concat(a), []); // [1,2,3,4]
```

`reduce` can express almost anything — but `map`, `filter`, `some`, and `Object.groupBy` communicate intent better and should be preferred when they fit.

### 9.5 Sorting

The default comparator converts elements to **strings** and sorts lexicographically, so numbers misbehave. Always pass a comparator for non-strings. `sort` mutates; `toSorted` does not. Sorting is stable in modern engines.

```js
[10, 1, 2].sort();                    // [1, 10, 2] — wrong for numbers
[10, 1, 2].sort((a, b) => a - b);     // [1, 2, 10] ascending
[10, 1, 2].sort((a, b) => b - a);     // [10, 2, 1] descending

const byName = (a, b) => a.name.localeCompare(b.name);
users.toSorted(byName);
```

For locale-aware text, `localeCompare` handles accents and case; a raw `<` comparison compares UTF-16 code units.

### 9.6 Iteration patterns

```js
for (const item of arr) { /* values, supports break/continue/await */ }
arr.forEach((item, index) => { /* no break; skips holes */ });
for (const [i, item] of arr.entries()) { }
```

Use `for...of` when you need early exit or `await`; use `forEach` only for simple side effects. `await` inside `forEach` does **not** wait — see §17.7.

### 9.7 Typed arrays

`Int8Array`, `Uint8Array`, `Float64Array`, and friends store raw binary data with fixed element types and length. They power canvas pixels, audio, WebGL, and network buffers. They are array-like but not arrays: `Array.isArray(new Uint8Array())` is `false`. Use `ArrayBuffer` and `DataView` for binary protocols.

---

## 10. Strings

Strings are immutable sequences of UTF-16 code units. Every “modifying” method returns a new string. Indexing reads code units, not user-perceived characters.

```js
const s = "héllo";
s.length;          // 5
s[0];              // "h"
"😀".length;       // 2 — surrogate pair
[... "😀"].length;  // 1 — code point iteration
```

### 10.1 Template literals

Backticks support interpolation and multi-line text. Tagged templates receive the literal chunks plus interpolated values, enabling DSLs (SQL, HTML, i18n).

```js
const user = { name: "Ada" };
const msg = `Hello ${user.name},
welcome back.`;

function tag(strings, ...values) {
  return strings.raw.reduce((out, s, i) => out + s + (values[i] ?? ""), "");
}
tag`Sum: ${1 + 2}`;   // "Sum: 3"
```

### 10.2 Methods

| Method | What it does | Example → result |
| --- | --- | --- |
| `at(i)` | Character at index; negatives from end | `"abc".at(-1)` → `"c"` |
| `charAt(i)` / `charCodeAt(i)` | UTF-16 unit / its code | |
| `codePointAt(i)` | Full Unicode code point | |
| `includes(sub)` | Contains substring | |
| `startsWith` / `endsWith` | Prefix / suffix test | |
| `indexOf` / `lastIndexOf` | Position or `-1` | |
| `slice(start, end)` | Substring; negatives allowed | `"hello".slice(-3)` → `"llo"` |
| `substring(start, end)` | Like slice but swaps and clamps | Avoid; prefer `slice` |
| `split(sep, limit)` | String → array | `"a,b".split(",")` → `["a","b"]` |
| `replace(pat, rep)` | First match | |
| `replaceAll(pat, rep)` | All matches; requires global regex | |
| `match(regex)` | Match array or `null` | |
| `matchAll(regex)` | Iterator of all matches (needs `g`) | |
| `search(regex)` | Index of first match | |
| `toUpperCase` / `toLowerCase` | Case conversion (locale-insensitive) | |
| `toLocaleUpperCase/LowerCase` | Locale-aware casing | |
| `trim` / `trimStart` / `trimEnd` | Strip whitespace | |
| `padStart(n, s)` / `padEnd` | Pad to length | `"7".padStart(3,"0")` → `"007"` |
| `repeat(n)` | Repeat | `"ab".repeat(3)` → `"ababab"` |
| `concat(...)` | Join strings | Prefer `+` or templates |
| `localeCompare(other)` | Locale-aware ordering | |
| `normalize(form)` | Unicode normalization | `"e\u0301".normalize("NFC")` |
| `isWellFormed()` / `toWellFormed()` | Lone surrogate checks | ES2024 |

### 10.3 Practical recipes

```js
const slugify = (text) =>
  text.toLowerCase().normalize("NFKD")
    .replace(/[\u0300-\u036f]/g, "")   // strip accents
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/(^-|-$)/g, "");

const titleCase = (s) =>
  s.replace(/\b\w/g, (c) => c.toUpperCase());

const truncate = (s, n) =>
  s.length <= n ? s : s.slice(0, n - 1).trimEnd() + "…";

const escapeHtml = (s) =>
  s.replace(/[&<>"']/g, (c) => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;",
  })[c]);
```

Converting to string: `String(x)` is explicit and safe; `` `${x}` `` invokes `Symbol.toPrimitive`/`toString`; `x + ""` also coerces but behaves oddly for objects and symbols.

---

## 11. Numbers, Math, and BigInt

JavaScript's `Number` type is a single IEEE-754 double-precision floating point value. It represents integers exactly up to `2^53 - 1` and cannot represent most decimal fractions exactly.

```js
0.1 + 0.2;                    // 0.30000000000000004
0.1 + 0.2 === 0.3;            // false
Number.MAX_SAFE_INTEGER;      // 9007199254740991
Number.MIN_SAFE_INTEGER;      // -9007199254740991
2 ** 53 === 2 ** 53 + 1;      // true — precision exhausted
```

### 11.1 Number statics

| Member | Use |
| --- | --- |
| `Number.isInteger(x)` | True for whole numbers (no coercion) |
| `Number.isSafeInteger(x)` | Within the exact-integer range |
| `Number.isFinite(x)` / `isFinite(x)` | Finite test; global version coerces |
| `Number.isNaN(x)` / `isNaN(x)` | NaN test; global version coerces |
| `Number.parseFloat` / `parseInt` | Parse leading numeric text; `parseInt` takes a radix |
| `Number.EPSILON` | Smallest difference near 1 |
| `Number.MAX_VALUE` / `MIN_VALUE` | Range limits |
| `Number.POSITIVE_INFINITY` / `NEGATIVE_INFINITY` | Infinity values |

```js
parseInt("10px", 10);      // 10  — stops at the first invalid char
parseFloat("3.14abc");     // 3.14
Number("10px");            // NaN — whole-string conversion
(1234.5678).toFixed(2);    // "1234.57" — returns a string
(255).toString(16);        // "ff"
Number("0b1010");          // 10
```

### 11.2 Floating-point practice

Compare with a tolerance, and do money in integer cents.

```js
const nearlyEqual = (a, b, eps = Number.EPSILON * 100) => Math.abs(a - b) < eps;

const cents = (dollars) => Math.round(dollars * 100);
const addMoney = (a, b) => (cents(a) + cents(b)) / 100;
addMoney(0.1, 0.2);        // 0.3

const roundTo = (n, places = 2) =>
  Math.round((n + Number.EPSILON) * 10 ** places) / 10 ** places;
```

### 11.3 `Math`

| Function | Meaning | Example |
| --- | --- | --- |
| `Math.round` | Nearest integer (half up) | `2.5` → `3`, `-2.5` → `-2` |
| `Math.floor` / `ceil` | Down / up | |
| `Math.trunc` | Drop the fraction toward zero | `-2.7` → `-2` |
| `Math.abs` | Magnitude | |
| `Math.sign` | `-1`, `0`, or `1` | |
| `Math.min` / `max` | Extremes | `Math.max(...arr)` |
| `Math.pow` / `**` | Power | |
| `Math.sqrt` / `cbrt` | Roots | |
| `Math.hypot` | Euclidean norm | |
| `Math.random` | `[0, 1)` | Not cryptographic |
| `Math.log`, `exp`, trig functions | Math library | |

```js
const randInt = (min, max) => Math.floor(Math.random() * (max - min + 1)) + min;
const clamp = (n, lo, hi) => Math.min(hi, Math.max(lo, n));

// Cryptographic randomness — passwords, tokens, IDs
crypto.getRandomValues(new Uint32Array(1))[0];
crypto.randomUUID();          // RFC 4122 v4 UUID
```

> `Math.random()` is fine for games and jitter, never for security. Use the Web Crypto API. For very large arrays, `Math.max(...arr)` can overflow the call stack; use `reduce`.

### 11.4 BigInt

`BigInt` represents arbitrary-precision integers. Literals end in `n`. It cannot be mixed with `Number` in arithmetic, and `Math` functions do not accept it.

```js
const big = 9007199254740993n;
big + 1n;                 // 9007199254740994n
big / 2n;                 // truncates toward zero
// big + 1;               // TypeError: cannot mix BigInt and Number
BigInt("123");            // 123n
// JSON.stringify(1n);    // TypeError — serialize as a string yourself
```

Use BigInt for database IDs, cryptography, and exact large-integer math — not for money in most apps (integer cents in `Number` is simpler) and not for performance-sensitive numeric loops.

### 11.5 Formatting with `Intl`

`toFixed` is fine for simple display; `Intl.NumberFormat` handles currency, grouping, and locale rules.

```js
new Intl.NumberFormat("en-US", { style: "currency", currency: "USD" })
  .format(1234.5);                                  // "$1,234.50"

new Intl.NumberFormat("de-DE").format(1234.5);      // "1.234,5"

new Intl.NumberFormat("en", { notation: "compact" })
  .format(1500000);                                 // "1.5M"

(0.256).toLocaleString("en", { style: "percent" }); // "26%"
```

---

## 12. Dates and Time

`Date` is a single instant in time (milliseconds since the Unix epoch, UTC) plus local-time accessors. It is mutable and has several API traps.

```js
const now = new Date();                 // current instant
const fromMs = new Date(0);             // 1970-01-01T00:00:00.000Z
const fromIso = new Date("2026-12-03T10:30:00Z");  // explicit UTC
const local = new Date(2026, 11, 3, 10, 30);       // local time; month is 0-based!
```

### 12.1 The traps

- **Months are 0-indexed** (`0` = January, `11` = December) but days of the month are 1-indexed.
- **`getDay()` is 0 = Sunday**, while `getDate()` is the day of the month.
- **Date-only ISO strings** (`"2026-12-03"`) parse as **UTC**; date-time strings without a zone parse as **local**.
- **`new Date("…")` parsing of non-ISO formats is implementation-defined.** Prefer ISO 8601 or explicit numeric arguments.
- **`Date` is mutable**: `setMonth` changes the instance in place, which breaks React state and shared references.
- **Adding 24 hours is not adding a day** across daylight-saving transitions.

```js
new Date("2026-12-03").getDate();        // 3
new Date("2026-12-03").getHours();       // 0 in UTC; may differ locally
new Date(2026, 11, 3).getMonth();        // 11
new Date("not a date").getTime();        // NaN
Number.isNaN(new Date("x").getTime());   // true — reliable validity test
```

### 12.2 Construction, reading, and arithmetic

| Operation | Code |
| --- | --- |
| Current timestamp | `Date.now()` |
| Parse ISO | `Date.parse("2026-12-03T10:30:00Z")` |
| To ISO (UTC) | `d.toISOString()` |
| To locale string | `d.toLocaleString("en-GB")` |
| Components (local) | `getFullYear`, `getMonth`, `getDate`, `getHours`, `getMinutes` |
| Components (UTC) | `getUTCFullYear`, `getUTCMonth`, … |
| Set components | `setFullYear`, `setMonth`, … |
| Difference | `b - a` (milliseconds) |
| Add time | `new Date(d.getTime() + 86_400_000)` |

```js
const start = Date.now();
await doWork();
const elapsedMs = Date.now() - start;

const daysBetween = (a, b) =>
  Math.round((b - a) / 86_400_000);

const startOfDay = (d) =>
  new Date(d.getFullYear(), d.getMonth(), d.getDate());

const addDays = (d, n) => {
  const copy = new Date(d);
  copy.setDate(copy.getDate() + n);   // calendar-aware, unlike +86400000
  return copy;
};
```

### 12.3 Formatting

```js
const fmt = new Intl.DateTimeFormat("en-US", {
  dateStyle: "long", timeStyle: "short", timeZone: "America/New_York",
});
fmt.format(new Date("2026-12-03T15:00:00Z"));   // "December 3, 2026 at 10:00 AM"

new Intl.RelativeTimeFormat("en", { numeric: "auto" })
  .format(-2, "day");                            // "2 days ago"
```

### 12.4 `Temporal` — the modern date API

`Temporal` fixes `Date`'s design flaws: immutable values, explicit time zones, separate calendar dates from instants, and first-class durations. It is shipping in current engines; check support before relying on it in older targets.

```js
const date = Temporal.PlainDate.from("2026-12-03");
date.add({ days: 30 }).toString();          // "2027-01-02"
date.dayOfWeek;                             // 4 (Thursday; 1 = Monday)

const meeting = Temporal.ZonedDateTime.from(
  "2026-12-03T10:00[Europe/London]"
);
meeting.withTimeZone("Asia/Tokyo").toString();

Temporal.Now.instant();                     // precise current instant
Temporal.PlainDate.from("2026-12-03").until("2027-01-02").days; // 30
```

> **Rule.** Store instants as ISO strings or epoch milliseconds (UTC). Convert to local time only for display. Never persist a `Date` object; serialize it.

# Part II — Data and Iteration

## 13. Collections: Map, Set, and Weak Collections

### 13.1 `Map` vs plain object

| Feature | `Object` | `Map` |
| --- | --- | --- |
| Key types | Strings and symbols | Any value, including objects |
| Key order | Integer keys first, then insertion | Pure insertion order |
| Size | `Object.keys(o).length` | `map.size` |
| Prototype keys | Inherited keys can collide | No prototype pollution |
| Iteration | `Object.entries` | Directly iterable |
| JSON | Native-ish | Needs conversion |
| Best for | Records with fixed shape | Dynamic keys, caches, counters |

```js
const map = new Map([["a", 1], ["b", 2]]);
map.set("c", 3).set("d", 4);      // chainable
map.get("a");                      // 1
map.has("b");                      // true
map.delete("c");                   // true
map.size;                          // 3

for (const [key, value] of map) { }
[...map.keys()];                   // ["a","b","d"]
Object.fromEntries(map);           // { a: 1, b: 2, d: 4 }
new Map(Object.entries({ x: 1 })); // Map { "x" => 1 }
```

Keys use **SameValueZero**: `NaN` equals `NaN` as a key, and `-0` and `+0` are the same key. Object keys are compared by reference, so two structurally equal objects are different keys.

```js
const cache = new Map();
const key = { id: 1 };
cache.set(key, "value");
cache.get({ id: 1 });              // undefined — different reference
```

### 13.2 `Set`

A set stores unique values using SameValueZero. Insertion order is preserved.

```js
const set = new Set([1, 2, 2, 3]);
set.size;                  // 3
set.add(4).add(4);         // still 4 elements
set.has(2);                // true
set.delete(1);
[...set];                  // [2, 3, 4]

const unique = (arr) => [...new Set(arr)];
```

**Set operations** (ES2025) return new sets and make set algebra readable:

```js
const a = new Set([1, 2, 3]);
const b = new Set([2, 3, 4]);

a.union(b);                  // Set {1,2,3,4}
a.intersection(b);           // Set {2,3}
a.difference(b);             // Set {1}
a.symmetricDifference(b);    // Set {1,4}
a.isSubsetOf(b);             // false
a.isSupersetOf(new Set([1]));// true
a.isDisjointFrom(new Set([9]));// true
```

### 13.3 Weak collections

`WeakMap` and `WeakSet` hold **weak** references: if nothing else references a key object, the entry disappears and the memory is reclaimed. Keys must be objects (or non-registered symbols in current engines); the collections are not iterable and have no `size`.

```js
const metadata = new WeakMap();

function attach(el) {
  metadata.set(el, { clicks: 0 });   // keyed by the element itself
  el.addEventListener("click", () => metadata.get(el).clicks++);
}
// When `el` is removed and unreferenced, its metadata goes with it.
```

Use weak collections for:

- **Private data** attached to objects you do not control.
- **Caches** keyed by objects where stale entries should not leak.
- **Bookkeeping** that must not keep DOM nodes alive.

`WeakRef` and `FinalizationRegistry` allow explicit weak references and cleanup callbacks, but timing is nondeterministic — never build correctness on them.

### 13.4 Copying: shallow vs deep

```js
const original = { a: 1, nested: { b: 2 } };

const shallow = { ...original };
shallow.nested.b = 99;
original.nested.b;                 // 99 — shared reference

const deep = structuredClone(original);   // handles Map, Set, Date, RegExp,
deep.nested.b = 42;                       // typed arrays, cycles, Blobs
original.nested.b;                        // 99 — independent
```

`structuredClone` cannot clone functions, DOM nodes, class instances with methods, or symbols. `JSON.parse(JSON.stringify(x))` is a legacy deep clone that silently loses `undefined`, functions, `Date` types, `Map`/`Set`, and throws on cycles — do not use it for cloning.

---

## 14. Destructuring, Spread, and Rest

### 14.1 Destructuring

Extract values by position (arrays/iterables) or by name (objects). Defaults apply only when the value is `undefined`.

```js
const [first, second = 2, ...rest] = [1, undefined, 3, 4];
// first=1, second=2, rest=[3,4]

const { name, age = 18, role: title = "user" } = { name: "Ada", role: "admin" };
// name="Ada", age=18, title="admin"

const { address: { city } } = user;        // nested

let a = 1, b = 2;
[a, b] = [b, a];                            // swap

for (const { id, tags = [] } of items) { }
```

Function parameters destructure the same way — a clean way to accept options objects:

```js
function render({ id, className = "", children = [] }) { }
render({ id: "app" });
```

### 14.2 Spread

Spread expands an iterable or object into a new context.

```js
Math.max(...[3, 1, 4]);            // 4
const copy = [...arr];             // shallow array copy
const merged = { ...a, ...b };     // later keys win
const chars = [..."hello"];        // ["h","e","l","l","o"]
const nodes = [...document.querySelectorAll("li")];  // NodeList -> Array
```

Spreading a string iterates code points, not UTF-16 units — the correct way to split emoji. Spreading an object copies own enumerable properties, ignores the prototype, and evaluates getters.

### 14.3 Rest

Rest collects the remainder. It must be last.

```js
const [head, ...tail] = [1, 2, 3];           // head=1, tail=[2,3]
const { password, ...safeUser } = user;      // omit a field
function log(level, ...messages) { }
```

`const { password, ...safeUser }` is the idiomatic “omit key” pattern; it copies the rest shallowly.

### 14.4 Defaults vs null

Defaults trigger on `undefined` only. If `null` is a meaningful input, handle it explicitly.

```js
const withDefault = (x = 5) => x;
withDefault(undefined);   // 5
withDefault(null);        // null

const robust = (x) => x ?? 5;
robust(null);             // 5
```

---

## 15. Iteration Protocols and Generators

### 15.1 The iteration protocol

An **iterable** has a `Symbol.iterator` method returning an **iterator** — an object with `next()` that returns `{ value, done }`. `for...of`, spread, `Array.from`, `Map`/`Set` constructors, and `yield*` all consume iterables.

```js
const range = {
  from: 1,
  to: 3,
  [Symbol.iterator]() {
    let current = this.from;
    const last = this.to;
    return {
      next: () => (current <= last
        ? { value: current++, done: false }
        : { value: undefined, done: true }),
    };
  },
};

[...range];          // [1, 2, 3]
for (const n of range) { }
```

```js
const iterable = [1, 2, 3];
const it = iterable[Symbol.iterator]();
it.next();           // { value: 1, done: false }
it.next();           // { value: 2, done: false }
```

### 15.2 Generators

A generator function pauses at each `yield` and resumes on `next()`. It produces values lazily — ideal for sequences, parsers, and streaming.

```js
function* ids() {
  let n = 0;
  while (true) yield ++n;          // infinite, but lazy
}
const gen = ids();
gen.next().value;                  // 1
gen.next().value;                  // 2

function* chain() {
  yield 1;
  yield* [2, 3];                   // delegate to another iterable
  return 4;                        // value is discarded by for...of
}
[...chain()];                      // [1, 2, 3]
```

Generators are **two-way**: `next(value)` sends a value back in, which becomes the result of the paused `yield`.

```js
function* conversation() {
  const name = yield "What is your name?";
  yield `Hello, ${name}`;
}
const g = conversation();
g.next().value;                    // "What is your name?"
g.next("Ada").value;               // "Hello, Ada"
```

### 15.3 Async generators

`async function*` yields promises and is consumed with `for await...of` — the natural fit for paginated APIs and streams.

```js
async function* pages(url) {
  let next = url;
  while (next) {
    const res = await fetch(next);
    const body = await res.json();
    yield body.items;
    next = body.next;
  }
}

for await (const items of pages("/api/items")) {
  render(items);
}
```

### 15.4 Iterator helpers

Modern engines add chainable helpers to iterators, so lazy pipelines no longer need intermediate arrays:

```js
[1, 2, 3, 4, 5].values()
  .filter((n) => n % 2 === 1)
  .map((n) => n * 10)
  .take(2)
  .toArray();                        // [10, 30]
```

Available helpers include `map`, `filter`, `take`, `drop`, `flatMap`, `reduce`, `some`, `every`, `find`, and `toArray`. They work on any iterator, including generator output.

---

## 16. Errors and Error Handling

### 16.1 Error types

| Type | Typical cause |
| --- | --- |
| `Error` | Generic application error |
| `TypeError` | Wrong type, calling a non-function, reading `null` property |
| `RangeError` | Value outside allowed range (e.g. invalid array length) |
| `ReferenceError` | Undeclared or TDZ variable |
| `SyntaxError` | Invalid syntax or malformed JSON |
| `URIError` | Malformed URI passed to encode/decode |
| `AggregateError` | Several errors at once (`Promise.any`, `Error` groups) |

### 16.2 `try` / `catch` / `finally`

```js
try {
  const data = JSON.parse(input);
  process(data);
} catch (err) {
  if (err instanceof SyntaxError) {
    console.error("Bad JSON:", err.message);
  } else {
    throw err;                       // never swallow unknown errors
  }
} finally {
  cleanup();                         // always runs, even on return/throw
}
```

`finally` runs on every exit path. If `finally` itself returns or throws, it **overrides** the pending result — avoid `return` inside `finally`. A `catch` binding can be omitted when unused: `catch { }`.

### 16.3 Custom errors

Subclass `Error`, set `name`, pass `cause` for context, and keep the stack.

```js
class ValidationError extends Error {
  constructor(message, { field, cause } = {}) {
    super(message, { cause });
    this.name = "ValidationError";
    this.field = field;
  }
}

throw new ValidationError("Email is invalid", { field: "email" });
```

`err.cause` preserves the original error without string concatenation. `err.stack` is non-standard but universally available and invaluable in logs.

### 16.4 Asynchronous errors

Rejections are not caught by a surrounding synchronous `try` unless awaited. Unhandled rejections surface globally:

```js
window.addEventListener("unhandledrejection", (event) => {
  report(event.reason);
  event.preventDefault();
});

process.on("unhandledRejection", (reason) => { });  // Node.js
```

### 16.5 Patterns

- **Fail fast** at boundaries: validate input, then trust it internally.
- **Wrap and rethrow** with context (`throw new Error("loading user", { cause: err })`).
- **Retry** only idempotent operations, with exponential backoff and a cap.
- **Result objects** avoid exceptions for expected outcomes: `{ ok: true, value }` versus `{ ok: false, error }`.
- **Never** use exceptions for ordinary control flow; they are for exceptional conditions.

```js
const result = await attempt(() => fetchJson(url));
if (!result.ok) showError(result.error);

async function attempt(fn) {
  try { return { ok: true, value: await fn() }; }
  catch (error) { return { ok: false, error }; }
}
```

---

## 17. Asynchronous JavaScript

### 17.1 The runtime model

JavaScript runs one synchronous stack at a time. When the stack empties, the event loop pulls the next **microtask** (promise callbacks, `queueMicrotask`, `MutationObserver`), draining that queue completely, then takes one **task** (timer, I/O, UI event), then may render. This ordering explains nearly every “why did this log after that” question.

```js
console.log("1 — sync");
setTimeout(() => console.log("4 — task"), 0);
Promise.resolve().then(() => console.log("3 — microtask"));
queueMicrotask(() => console.log("3b — microtask"));
console.log("2 — sync");

// Output: 1, 2, 3, 3b, 4
```

Microtasks can starve rendering if they keep enqueueing more microtasks. Long synchronous work blocks everything: no clicks, no paint, no timers.

### 17.2 Callbacks

The original async pattern: pass a function to call later. Node popularized **error-first** callbacks.

```js
fs.readFile("data.txt", "utf8", (err, text) => {
  if (err) return handle(err);
  console.log(text);
});
```

Deep nesting (“callback hell”) loses error handling and control flow; promises and `async/await` solve this. Callbacks remain correct for event listeners and one-shot APIs.

### 17.3 Promises

A promise is a placeholder for a future value. It is in one of three states: **pending**, **fulfilled**, or **rejected** — and settles once, immutably.

```js
const p = new Promise((resolve, reject) => {
  // executor runs synchronously
  if (ok) resolve(value);
  else reject(new Error("failed"));
});

p.then(onFulfilled)
 .catch(onRejected)
 .finally(() => { });     // no value, passes result through
```

Rules that matter:

- `then` callbacks always run **asynchronously**, even on an already-settled promise.
- Returning a value from `then` resolves the next promise with it.
- Returning a promise **adopts** its state (flattening).
- Throwing inside `then` rejects the chain.
- `.catch` is sugar for `.then(undefined, fn)` and catches everything upstream.
- A rejection with no handler becomes an unhandled rejection.

```js
fetch("/api/user")
  .then((res) => {
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return res.json();
  })
  .then((user) => render(user))
  .catch((err) => console.error(err))
  .finally(() => hideSpinner());
```

### 17.4 Combinators

| Method | Settles when | Result |
| --- | --- | --- |
| `Promise.all([...])` | All fulfil, or first rejects | Array of values; rejects fast |
| `Promise.allSettled([...])` | All settle | `{status, value}` or `{status, reason}` |
| `Promise.race([...])` | First settles | That value or error |
| `Promise.any([...])` | First fulfils, or all reject | Value; else `AggregateError` |
| `Promise.withResolvers()` | — | `{ promise, resolve, reject }` |
| `Promise.try(fn)` | `fn` returns/throws | Wraps sync throws into a promise |

```js
const results = await Promise.allSettled(urls.map(load));
const ok = results.filter((r) => r.status === "fulfilled").map((r) => r.value);

const [user, posts] = await Promise.all([loadUser(id), loadPosts(id)]);
```

`Promise.withResolvers` is the modern way to expose a promise's controls without the executor dance:

```js
const { promise, resolve, reject } = Promise.withResolvers();
button.onclick = () => resolve("clicked");
await promise;
```

### 17.5 `async` / `await`

An `async` function always returns a promise. `await` pauses the function until the awaited promise settles, then resumes with the value or throws the reason. The syntax makes asynchronous code read like synchronous code.

```js
async function loadDashboard(userId) {
  try {
    const user = await loadUser(userId);        // wait
    const posts = await loadPosts(userId);      // wait
    return { user, posts };
  } catch (err) {
    console.error("Dashboard failed", err);
    throw err;
  }
}
```

**Sequential vs parallel.** Awaiting independent work one after another serializes it. Start all promises first, then await the group.

```js
// Slow: total time = sum of both
const user = await loadUser(id);
const posts = await loadPosts(id);

// Fast: total time = max of both
const [user2, posts2] = await Promise.all([loadUser(id), loadPosts(id)]);
```

### 17.6 `await` in loops and callbacks

`arr.forEach(async (x) => { await f(x); })` does **not** wait for the callbacks; `forEach` ignores returned promises. Use `for...of` for sequential work or `Promise.all` for parallel work.

```js
for (const item of items) {
  await process(item);                  // sequential, awaited
}

await Promise.all(items.map(process));  // parallel, awaited together

// Concurrency limit — never fire 10,000 requests at once
async function mapLimit(items, limit, fn) {
  const results = [];
  let i = 0;
  const workers = Array.from({ length: Math.min(limit, items.length) }, async () => {
    while (i < items.length) {
      const index = i++;
      results[index] = await fn(items[index], index);
    }
  });
  await Promise.all(workers);
  return results;
}
```

### 17.7 Timers

`setTimeout(fn, ms)` schedules a task; `setInterval` repeats; both return IDs for cancellation. Delays are minimums, not guarantees — the callback waits for the stack and the task queue. Nested timers are clamped (roughly 4 ms after five levels).

```js
const id = setTimeout(() => { }, 1000);
clearTimeout(id);

const interval = setInterval(poll, 5000);
clearInterval(interval);

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
await sleep(500);
```

Do not use timers to sequence dependent work; use promises. Use timers for delays and polling only.

### 17.8 Cancellation

`AbortController` provides a standard cancellation signal across `fetch`, streams, and many APIs.

```js
const controller = new AbortController();
const { signal } = controller;

fetch("/api/slow", { signal })
  .then((r) => r.json())
  .catch((err) => {
    if (err.name === "AbortError") return;   // expected
    throw err;
  });

// Cancel after 3 seconds
const timeout = setTimeout(() => controller.abort(), 3000);
```

Modern shorthand: `AbortSignal.timeout(3000)`, and `AbortSignal.any([a, b])` to combine signals. Pass the signal into your own async functions and check `signal.aborted` or listen for `abort`.

### 17.9 Retry with backoff

```js
async function retry(fn, { attempts = 3, base = 300 } = {}) {
  let lastError;
  for (let i = 0; i < attempts; i++) {
    try {
      return await fn();
    } catch (err) {
      lastError = err;
      if (i < attempts - 1) {
        const delay = base * 2 ** i + Math.random() * 100;  // jitter
        await new Promise((r) => setTimeout(r, delay));
      }
    }
  }
  throw lastError;
}
```

Only retry transient failures (network errors, 429, 5xx). Never retry non-idempotent writes without an idempotency key.

---

## 18. Modules

### 18.1 ES modules (ESM)

ESM is the standard. Files are strict-mode, have their own scope, are evaluated once, and expose **live bindings** (imports reflect later changes to the exported binding).

```js
// math.js
export const PI = 3.14159;
export function area(r) { return PI * r ** 2; }
export default class Circle { }

// app.js
import Circle, { PI, area } from "./math.js";
import * as math from "./math.js";
import { area as circleArea } from "./math.js";

export { PI as pi };
export * from "./other.js";
```

- Specifiers need extensions in browsers (`./math.js`), not in bundlers.
- Imports are **hoisted** and read-only; you cannot assign to an imported binding.
- The module graph is evaluated depth-first; cycles are allowed but bindings may be uninitialized during evaluation.
- Top-level `await` is allowed in modules and blocks dependents until settled.

```js
const module = await import("./heavy.js");   // dynamic, lazy, returns a promise
module.default();
```

`import.meta` exposes module metadata: `import.meta.url`, `import.meta.dirname` (Node), `import.meta.env` (Vite).

Import attributes load non-JS resources:

```js
import data from "./config.json" with { type: "json" };
```

### 18.2 CommonJS (CJS)

Node's original system: synchronous `require`, `module.exports`, and `__dirname`/`__filename`. It is still everywhere in the npm ecosystem.

```js
const fs = require("node:fs");
const { join } = require("node:path");

module.exports = { start };
exports.start = start;          // same object, but don't reassign `exports`
```

### 18.3 Choosing and interop

| Aspect | ESM | CJS |
| --- | --- | --- |
| Loading | Async, static analysis, tree-shakeable | Sync, runtime |
| Top-level await | Yes | No |
| `this` at top level | `undefined` | `module.exports` |
| File hints | `.mjs`, `"type": "module"` | `.cjs`, default |
| Browser support | Native | Needs a bundler |

In `package.json`, `"type": "module"` makes `.js` files ESM. The `exports` field controls what consumers can import and enables conditional entry points (`import`, `require`, `browser`, `node`). ESM can import CJS (default export is `module.exports`); CJS cannot `require` an ESM module synchronously.

---

## 19. Regular Expressions

Regular expressions describe patterns in text. They are powerful for **matching and extracting**, and a poor tool for parsing nested structures (HTML, JSON) or validating complex formats strictly.

### 19.1 Creating and flags

```js
const re1 = /ab+c/gi;                 // literal, compiled once
const re2 = new RegExp("ab+c", "gi"); // dynamic patterns
```

| Flag | Meaning |
| --- | --- |
| `g` | Global — find all matches; affects `lastIndex` and `exec` |
| `i` | Case-insensitive |
| `m` | `^` and `$` match at line boundaries |
| `s` | Dot matches newlines (dotAll) |
| `u` | Unicode mode — code points, escapes, properties |
| `v` | Unicode sets — extended character classes (ES2024) |
| `y` | Sticky — match exactly at `lastIndex` |
| `d` | Record match indices (`match.indices`) |

### 19.2 Syntax

| Construct | Meaning | Example |
| --- | --- | --- |
| `.` | Any char except newline | `a.c` |
| `\d` `\D` | Digit / non-digit | `\d+` |
| `\w` `\W` | Word char / non-word | `[A-Za-z0-9_]` |
| `\s` `\S` | Whitespace / non-whitespace | |
| `\b` | Word boundary | `\bcat\b` |
| `^` `$` | Start / end (of string or line with `m`) | |
| `[abc]` `[^abc]` | Character set / negation | `[aeiou]` |
| `[a-z0-9]` | Range | |
| `*` `+` `?` | 0+, 1+, 0 or 1 | `colou?r` |
| `{n}` `{n,}` `{n,m}` | Exact / at least / range | `\d{3}-\d{4}` |
| `*?` `+?` `??` | Lazy versions | `<.+?>` |
| `(...)` | Capturing group | `(ab)+` |
| `(?:...)` | Non-capturing group | `(?:ab)+` |
| `(?<name>...)` | Named capture | `(?<year>\d{4})` |
| `\1` / `\k<name>` | Backreference | `(\w)\1` |
| `a\|b` | Alternation | `cat\|dog` |
| `(?=...)` `(?!...)` | Lookahead | `\d+(?=px)` |
| `(?<=...)` `(?<!...)` | Lookbehind | `(?<=\$)\d+` |
| `\p{L}` | Unicode property (with `u`) | Letters |

### 19.3 Methods

```js
/ab/.test("abc");                       // true — boolean test
/ab/.exec("abc");                       // ["ab", index: 0, input: "abc"]

"a1b2".match(/\d/g);                    // ["1","2"] — strings, no groups
[...("a1b2".matchAll(/(?<letter>[a-z])(?<digit>\d)/g))];
// [{ groups: { letter: "a", digit: "1" }, ... }, ...]

"2026-12-03".replace(/(\d{4})-(\d{2})-(\d{2})/, "$3/$2/$1");
// "03/12/2026"

"price: 42".replace(/(?<amount>\d+)/, (m, p1, offset, str, groups) => {
  return `$${Number(groups.amount) * 2}`;
});

"a, b,c".split(/\s*,\s*/);              // ["a","b","c"]
```

- With `g`, `exec` is stateful via `lastIndex`; reset it (`re.lastIndex = 0`) or create a fresh regex per call.
- `match` with `g` returns only whole matches; use `matchAll` when you need groups.
- `replace` replacement strings support `$&` (whole match), `$1` (numbered capture), and `$<name>` (named capture). Use a function replacer for computed replacements.
- `split` includes capturing groups in the output — usually not what you want.

### 19.4 Named groups

```js
const date = /(?<year>\d{4})-(?<month>\d{2})-(?<day>\d{2})/;
const { groups } = date.exec("2026-12-03");
groups.year;     // "2026"
groups.day;      // "03"
```

Named groups make extraction self-documenting and survive pattern edits.

### 19.5 Practical patterns

```js
const patterns = {
  email: /^[^\s@]+@[^\s@]+\.[^\s@]+$/,          // shape check only
  url: /^https?:\/\/[^\s/$.?#].[^\s]*$/i,
  hexColor: /^#(?:[0-9a-f]{3}|[0-9a-f]{6})$/i,
  uuid: /^[0-9a-f]{8}-[0-9a-f]{4}-[1-5][0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i,
  isoDate: /^\d{4}-\d{2}-\d{2}$/,
  strongPassword: /^(?=.*[a-z])(?=.*[A-Z])(?=.*\d).{8,}$/,
};
```

### 19.6 Pitfalls

- **Catastrophic backtracking.** Nested quantifiers like `(a+)+$` can take exponential time on crafted input. Avoid nested repetition; bound repetition; test with long non-matching strings.
- **Escaping.** In a `RegExp` string, backslashes double: `"\\d+"`. Use `RegExp.escape(str)` (ES2025) when building a pattern from user text.
- **Dot does not match newlines** unless `s` is set.
- **`g` state leaks** between `.test()` calls on the same regex instance.
- **`$` and `^`** are line anchors only with `m`; otherwise they anchor the whole string.
- **Unicode.** Without `u`, `.` and quantifiers operate on UTF-16 units and can split surrogate pairs. Use `/u` (or `v`) for user-facing text.
- **Email validation** with a monster regex is a losing game; check shape, then send a verification email.

# Part III — The Platform

## 20. The Browser: DOM, Events, and Web APIs

JavaScript in the browser exists to manipulate a document, react to users, and talk to the network. The DOM is a live tree of nodes; most “browser bugs” are really misunderstandings of when that tree changes and how events travel.

### 20.1 Selecting elements

```js
document.getElementById("app");                 // fastest, single
document.querySelector(".card");                // first CSS match
document.querySelectorAll(".card");             // static NodeList
document.getElementsByClassName("card");        // live HTMLCollection
element.closest("section");                     // nearest ancestor match
element.matches(".active");                     // boolean test
```

`querySelectorAll` returns a **static** list — it does not update when the DOM changes. `getElementsByClassName` returns a **live** collection. Convert to an array with `[...list]` or `Array.from(list)` before using array methods.

### 20.2 Traversal

| Property | Meaning |
| --- | --- |
| `parentElement` / `parentNode` | Parent (element vs any node) |
| `children` | Live collection of child **elements** |
| `childNodes` | Live collection including text/comment nodes |
| `firstElementChild` / `lastElementChild` | Element children only |
| `nextElementSibling` / `previousElementSibling` | Element siblings |
| `closest(sel)` | Self or nearest ancestor matching |
| `elements` (on forms) | Named form controls |

Text nodes (whitespace, comments) sit between elements. Prefer the `Element` variants unless you genuinely need nodes.

### 20.3 Creating and changing content

```js
const card = document.createElement("article");
card.className = "card";
card.classList.add("is-loading");
card.dataset.userId = "42";           // -> data-user-id="42"
card.textContent = "Hello";           // safe: text only
card.innerHTML = "<strong>Hi</strong>"; // parses HTML — XSS risk
card.style.setProperty("--gap", "8px");

parent.append(card);                  // strings become text nodes
parent.prepend(card);
card.before(header);
card.after(footer);
card.replaceWith(other);
card.remove();

list.insertAdjacentHTML("beforeend", "<li>New</li>");
```

`textContent` is safe and fast. `innerHTML` parses markup and executes nothing directly, but it can create elements with `onerror`/`href="javascript:"` — **never** insert untrusted HTML without sanitizing it (DOMPurify).

```js
// Build many nodes off-DOM, then insert once
const frag = document.createDocumentFragment();
items.forEach((item) => frag.append(renderItem(item)));
list.append(frag);
```

`cloneNode(true)` copies a subtree (deep). It does not copy event listeners registered with `addEventListener`.

### 20.4 Attributes, classes, and geometry

```js
el.getAttribute("href");
el.setAttribute("aria-expanded", "true");
el.removeAttribute("disabled");
el.hasAttribute("hidden");

el.classList.toggle("open", isOpen);
el.classList.replace("old", "new");

const rect = el.getBoundingClientRect();  // viewport-relative box
rect.width; rect.top; rect.bottom;

el.scrollIntoView({ behavior: "smooth", block: "start" });
window.scrollY; window.innerHeight;
```

Reading layout properties (`offsetWidth`, `getBoundingClientRect`) forces the browser to compute layout. Batch reads, then batch writes, to avoid layout thrashing (§23.2).

### 20.5 Events

```js
button.addEventListener("click", (event) => {
  event.preventDefault();          // cancel default behavior if cancelable
  event.stopPropagation();         // stop bubbling to ancestors
  console.log(event.target);       // the element that fired
  console.log(event.currentTarget); // the element whose listener runs
}, { once: true, passive: true });
```

| Option | Effect |
| --- | --- |
| `capture: true` | Run during the capture phase (top-down) |
| `once: true` | Remove the listener after one call |
| `passive: true` | Promise not to call `preventDefault`; enables scroll optimization |
| `signal` | An `AbortSignal` that removes the listener when aborted |

Events flow **capture → target → bubble**. Most listeners run in the bubble phase, so a click on a child also reaches ancestors. That enables **event delegation**:

```js
list.addEventListener("click", (event) => {
  const row = event.target.closest("[data-id]");
  if (!row || !list.contains(row)) return;
  select(row.dataset.id);
});
```

Delegation means one listener for many current and future children — fewer listeners, less cleanup.

### 20.6 Common event types

| Category | Events |
| --- | --- |
| Pointer/mouse | `click`, `dblclick`, `pointerdown`, `pointermove`, `pointerup`, `contextmenu` |
| Keyboard | `keydown`, `keyup` (use `event.key`, not deprecated `keyCode`) |
| Input/forms | `input`, `change`, `submit`, `focus`, `blur`, `invalid` |
| Document | `DOMContentLoaded`, `load`, `beforeunload`, `visibilitychange` |
| Media | `play`, `pause`, `timeupdate`, `ended` |
| Drag/drop | `dragstart`, `dragover`, `drop` |
| Animation | `animationend`, `transitionend` |

```js
document.addEventListener("keydown", (e) => {
  if (e.key === "Escape") closeDialog();
  if ((e.ctrlKey || e.metaKey) && e.key === "k") {
    e.preventDefault();
    openSearch();
  }
});
```

Custom events carry structured data:

```js
el.dispatchEvent(new CustomEvent("cart:add", {
  detail: { id, qty },
  bubbles: true,
}));
```

### 20.7 Script loading

```html
<script src="app.js"></script>            <!-- blocks parsing -->
<script src="app.js" defer></script>      <!-- after parse, in order -->
<script src="app.js" async></script>      <!-- whenever ready, order not guaranteed -->
<script type="module" src="app.js"></script> <!-- deferred by default -->
```

`DOMContentLoaded` fires after HTML is parsed; `load` waits for images and stylesheets. With `defer`, scripts run before `DOMContentLoaded`.

### 20.8 Forms

```js
form.addEventListener("submit", (event) => {
  event.preventDefault();
  const data = new FormData(form);
  const payload = Object.fromEntries(data);
  fetch("/api/signup", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
});

input.checkValidity();               // runs constraint validation
input.setCustomValidity("Too short");
input.reportValidity();              // shows the browser message
```

`FormData` handles file inputs and URL-encodes fields. For JSON APIs, convert it. Constraint validation (`required`, `minlength`, `pattern`, `type="email"`) is free UX, but always validate again on the server.

### 20.9 Storage

| API | Capacity | Sync? | Lifetime | Use for |
| --- | --- | --- | --- | --- |
| `localStorage` | ~5 MB | Yes | Until cleared | Preferences, tokens (with care) |
| `sessionStorage` | ~5 MB | Yes | Tab session | Drafts, per-tab state |
| Cookies | ~4 KB each | Yes | Expiry / session | Auth sessions, server-readable flags |
| IndexedDB | Large | No | Until cleared | Offline data, files, caches |
| Cache API | Large | No | Until cleared | HTTP responses for offline |

```js
localStorage.setItem("theme", "dark");
localStorage.getItem("theme");     // "dark" or null
localStorage.removeItem("theme");

// Values are strings — serialize structures
const prefs = JSON.parse(localStorage.getItem("prefs") ?? "{}");
localStorage.setItem("prefs", JSON.stringify({ ...prefs, theme: "dark" }));
```

`localStorage` is synchronous and per-origin; it blocks the main thread and is not shared between subdomains. It is not a database. Cookies are the only storage automatically sent with requests; set `Secure`, `SameSite=Lax` or `Strict`, and preferably `HttpOnly` from the server.

### 20.10 `fetch`

```js
const res = await fetch("/api/users?page=2", {
  method: "GET",
  headers: { Accept: "application/json" },
  credentials: "same-origin",
  signal: AbortSignal.timeout(5000),
});

if (!res.ok) throw new Error(`HTTP ${res.status}`);
const users = await res.json();
```

- `fetch` rejects only on **network failure**, not on 404/500. Check `res.ok` or `res.status`.
- The body can be read **once**; `json()`, `text()`, `blob()`, and `arrayBuffer()` consume it.
- POST JSON: set `Content-Type: application/json` and `JSON.stringify(body)`.
- CORS is enforced by the browser; the server must send the right headers for cross-origin requests.
- Streaming: `res.body` is a `ReadableStream`; read chunks for progress or large payloads.
- Always attach a timeout or signal to user-facing requests.

```js
const res = await fetch("/api/items", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ name: "New" }),
});
```

### 20.11 URL and query strings

```js
const url = new URL("/search", location.origin);
url.searchParams.set("q", "js reference");
url.searchParams.append("tag", "docs");
url.toString();                       // ".../search?q=js+reference&tag=docs"

const params = new URLSearchParams(location.search);
params.get("q");                      // decoded value
params.has("tag");

new URL("https://example.com/a/b?x=1").pathname;  // "/a/b"
```

`URL` and `URLSearchParams` handle encoding correctly; manual string concatenation does not.

### 20.12 History and navigation

```js
history.pushState({ page: 2 }, "", "/page/2");  // no reload
history.replaceState({ page: 2 }, "", "/page/2");

window.addEventListener("popstate", (event) => {
  render(event.state);
});
```

Client-side routers build on `pushState` plus `popstate`. `location.assign(url)` navigates; `location.reload()` reloads; `location.hash` changes fire `hashchange`.

### 20.13 Animation

Prefer CSS transitions/animations for declarative motion; use `requestAnimationFrame` for JS-driven animation. It runs before paint, typically 60 or 120 times per second.

```js
let start;
function step(timestamp) {
  if (!start) start = timestamp;
  const progress = Math.min((timestamp - start) / 500, 1);
  box.style.transform = `translateX(${progress * 200}px)`;
  if (progress < 1) requestAnimationFrame(step);
}
requestAnimationFrame(step);
```

Animate `transform` and `opacity` — they can be GPU-composited. Animating `width`, `top`, or `margin` triggers layout every frame. The Web Animations API (`el.animate(keyframes, options)`) offers a promise-based middle ground.

### 20.14 Observers

```js
const io = new IntersectionObserver((entries) => {
  for (const entry of entries) {
    if (entry.isIntersecting) loadImage(entry.target);
  }
}, { rootMargin: "200px" });
io.observe(img);

const ro = new ResizeObserver((entries) => {
  for (const entry of entries) layout(entry.contentRect);
});
ro.observe(container);

const mo = new MutationObserver((mutations) => {
  for (const m of mutations) console.log(m.type, m.target);
});
mo.observe(el, { childList: true, subtree: true, attributes: true });
```

`IntersectionObserver` powers lazy loading and infinite scroll far more efficiently than scroll listeners. `ResizeObserver` replaces window-resize hacks. Disconnect observers when the target is gone.

### 20.15 Workers, sockets, and streams

```js
// main.js
const worker = new Worker("worker.js", { type: "module" });
worker.postMessage({ cmd: "parse", text });
worker.onmessage = (e) => console.log(e.data);

// worker.js — no DOM access, separate thread
self.onmessage = ({ data }) => {
  const result = heavyParse(data.text);
  self.postMessage(result);          // structured clone
};
```

Workers keep heavy computation off the main thread. Data crosses via structured clone (functions cannot be sent); transferables (`ArrayBuffer`) move ownership instead of copying.

`WebSocket` gives full-duplex messaging; `EventSource` gives one-way server-sent events with automatic reconnect; `ReadableStream`/`WritableStream` handle incremental data for fetch, files, and compression.

### 20.16 Security essentials

- **XSS** is the dominant browser risk: untrusted strings reaching `innerHTML`, `insertAdjacentHTML`, `eval`, or `javascript:` URLs. Use `textContent`, sanitize with DOMPurify, and adopt a Content-Security-Policy.
- **CSRF** tricks a logged-in browser into sending a state-changing request. Use `SameSite` cookies, CSRF tokens, and never mutate state on `GET`.
- **Same-origin policy** blocks cross-origin reads unless CORS explicitly allows them; it does not block cross-origin writes or resource embedding.
- **Secrets never belong in front-end code**; anything shipped to the browser is public.
- **`eval`, `new Function`, and `document.write`** are injection vectors and deoptimize the engine. Avoid them.

---

## 21. Advanced Language Features

### 21.1 Symbols

Symbols are unique, immutable primitives usable as property keys. They avoid name collisions and power language protocols.

```js
const id = Symbol("id");
const obj = { [id]: 1 };              // not in Object.keys or JSON

Symbol.for("app.user");               // global registry — same symbol everywhere
Symbol.keyFor(Symbol.for("app.user")); // "app.user"

// Well-known symbols customize language behavior
class Range {
  *[Symbol.iterator]() { yield 1; yield 2; }
}
[...new Range()];                     // [1, 2]
```

`Symbol.toPrimitive`, `Symbol.toStringTag`, `Symbol.hasInstance`, `Symbol.asyncIterator`, and `Symbol.dispose` are hooks the engine calls automatically.

### 21.2 Proxy and Reflect

A `Proxy` wraps an object and intercepts operations through **traps**. `Reflect` performs the default operation, which is how you forward correctly.

```js
const validator = new Proxy({}, {
  set(target, key, value) {
    if (key === "age" && typeof value !== "number") {
      throw new TypeError("age must be a number");
    }
    return Reflect.set(target, key, value);
  },
  get(target, key) {
    return key in target ? Reflect.get(target, key) : `no ${String(key)}`;
  },
});

validator.age = 30;
validator.age;        // 30
validator.email;      // "no email"
```

| Trap | Intercepts |
| --- | --- |
| `get` / `set` | Property read / write |
| `has` | `in` operator |
| `deleteProperty` | `delete` |
| `ownKeys` | `Object.keys`, iteration |
| `apply` / `construct` | Function calls / `new` |
| `getPrototypeOf` / `setPrototypeOf` | Prototype access |

Proxies enable validation, logging, defaults, and reactive state (Vue 3's reactivity uses them). They add overhead and cannot intercept private fields; use them deliberately, not everywhere.

### 21.3 JSON

```js
JSON.stringify({ a: 1, b: undefined, c: () => {} });
// '{"a":1}' — undefined and functions are dropped

JSON.stringify(obj, ["id", "name"], 2);      // key allow-list, pretty print
JSON.stringify(obj, (key, value) =>          // replacer function
  key === "password" ? undefined : value);

JSON.parse(text, (key, value) =>             // reviver
  key === "date" ? new Date(value) : value);

JSON.stringify({ toJSON() { return { ok: true }; } });  // custom serialization
```

JSON has no `undefined`, functions, BigInt, `Map`, `Set`, or circular references. `Date` serializes via `toJSON` to an ISO string. `JSON.stringify` throws on cycles and on BigInt. For rich data, use `structuredClone` locally and define explicit wire formats across the network.

### 21.4 `Intl`

The `Intl` namespace provides locale-aware formatting without bundling data.

```js
new Intl.DateTimeFormat("ja-JP", { dateStyle: "full" }).format(new Date());
new Intl.NumberFormat("de-DE", { style: "currency", currency: "EUR" }).format(9.99);
new Intl.RelativeTimeFormat("en", { numeric: "auto" }).format(-1, "hour");
new Intl.PluralRules("en").select(1);         // "one"
new Intl.ListFormat("en").format(["a", "b", "c"]); // "a, b, and c"
new Intl.Collator("sv").compare("ä", "z");    // locale-correct ordering
new Intl.Segmenter("en", { granularity: "word" }).segment(text);
```

Use `Intl` instead of hand-rolled formatting; it handles pluralization, currency, calendars, and time zones correctly.

### 21.5 Resource management with `using`

`using` declarations call `[Symbol.dispose]()` automatically at scope exit — deterministic cleanup for handles, locks, and connections.

```js
class TempFile {
  constructor(path) { this.path = path; }
  [Symbol.dispose]() { fs.unlinkSync(this.path); }
}

{
  using file = new TempFile("tmp.txt");
  // ... use file
} // unlink runs here, even on throw
```

`await using` works with `[Symbol.asyncDispose]`. Support is recent; transpilers can lower it.

### 21.6 Decorators

Decorators are a stage-3 proposal for annotating classes and members. They are widely used through TypeScript and bundlers; runtime support is still settling, so treat them as a compile-time tool.

```js
function logged(value, context) {
  if (context.kind === "method") {
    return function (...args) {
      console.log(`calling ${context.name}`);
      return value.apply(this, args);
    };
  }
}

class Service {
  @logged
  fetch() { }
}
```

### 21.7 Things to avoid

| Feature | Why | Alternative |
| --- | --- | --- |
| `eval` / `new Function` | Injection, CSP violations, deoptimization | Parse data, use a sandbox |
| `with` | Ambiguous scope, forbidden in strict mode | Destructure explicitly |
| `document.write` | Destroys the document after load | DOM APIs |
| `__proto__` assignment | Prototype pollution risk | `Object.create`, `setPrototypeOf` |
| Modifying built-in prototypes | Global breakage, collisions | Utility functions |
| `arguments` object | Not a real array, no arrows | Rest parameters |

---

# Part IV — Craft

## 22. Patterns and Architecture

Patterns are vocabulary for recurring shapes. Use them when they reduce coupling, not to decorate code.

### 22.1 Module pattern

Encapsulate private state and expose a small surface. ES modules make this native; the closure form still appears in single-file scripts.

```js
const store = (() => {
  let state = { count: 0 };
  return {
    increment: () => ++state.count,
    getState: () => ({ ...state }),   // return a copy, not the internals
  };
})();
```

### 22.2 Factory

A function returns objects without callers using `new`. Useful when construction is conditional or configured.

```js
function createLogger(level = "info") {
  const levels = { debug: 10, info: 20, warn: 30, error: 40 };
  return {
    log(lvl, msg) {
      if (levels[lvl] >= levels[level]) console[lvl](msg);
    },
  };
}
```

### 22.3 Observer / pub-sub

Decouple producers from consumers. The DOM's `addEventListener` is the built-in version; a small emitter covers application events.

```js
function createEmitter() {
  const listeners = new Map();
  return {
    on(event, fn) {
      if (!listeners.has(event)) listeners.set(event, new Set());
      listeners.get(event).add(fn);
      return () => listeners.get(event).delete(fn); // unsubscribe
    },
    emit(event, payload) {
      listeners.get(event)?.forEach((fn) => fn(payload));
    },
  };
}
```

Always return an unsubscribe function; leaked listeners are the most common memory leak in UI code.

### 22.4 Strategy

Replace branching with interchangeable functions.

```js
const pricing = {
  basic: (n) => n * 10,
  pro: (n) => n * 8,
  enterprise: (n) => n * 5,
};
const total = (plan, seats) => (pricing[plan] ?? pricing.basic)(seats);
```

### 22.5 Composition and dependency injection

Small pure functions compose; dependencies passed as parameters are testable and replaceable.

```js
const createUserService = ({ db, mailer, clock = () => new Date() }) => ({
  async register(input) {
    const user = await db.users.insert({ ...input, createdAt: clock() });
    await mailer.sendWelcome(user.email);
    return user;
  },
});
```

### 22.6 Architectural habits

- **Separate concerns**: pure domain logic, I/O at the edges, UI rendering last.
- **Keep functions small** and name them for intent (`loadActiveUsers`, not `getData`).
- **Validate at boundaries** (HTTP, forms, storage) and trust types internally.
- **Prefer explicit data flow** over shared mutable globals.
- **Colocate** code by feature; avoid deep generic folders until scale demands them.
- **Write tests at the behavior level**; use `node:test`, Vitest, or Jest. Test pure functions heavily, I/O with fakes.
- **Use TypeScript** for anything larger than a script; types catch whole classes of runtime errors and document contracts. JSDoc with `// @ts-check` is a lightweight middle ground.

---

## 23. Pitfalls and Performance

### 23.1 The gotcha table

| Symptom | Cause | Fix |
| --- | --- | --- |
| `this` is `undefined` in a callback | Method passed unbound | Arrow function or `.bind()` |
| Loop logs the final index | `var` closure shares one binding | Use `let` |
| `[1,10,2].sort()` gives `[1,10,2]` | Default sort is lexicographic | Pass `(a,b) => a-b` |
| `0.1 + 0.2 !== 0.3` | Binary floating point | Compare with epsilon; integer cents |
| `await` in `forEach` does nothing | `forEach` ignores returned promises | `for...of` or `Promise.all(map)` |
| Array mutation leaks between components | Shared reference | Copy with spread / `toSorted` |
| `JSON.parse(JSON.stringify(x))` loses data | JSON type limits | `structuredClone` |
| `null` crashes property access | Missing guard | `?.` and `??` |
| `"1" == 1` is `true` | Loose equality coercion | `===` |
| `parseInt` surprises | It receives the array index as the radix | Pass a function: `map(x => parseInt(x, 10))` |
| `NaN` comparisons never match | `NaN !== NaN` | `Number.isNaN` |
| Deleting array elements leaves holes | `delete arr[i]` | `splice` |
| `map` over sparse arrays skips holes | Holes are not elements | `Array.from` to normalize |
| Async error escapes `try` | Missing `await` | `await` or `.catch` |
| Memory grows over time | Listeners, timers, closures retained | Cleanup on unmount; `AbortController` |
| Date is off by hours | UTC vs local parsing | ISO with `Z`; explicit time zones |

### 23.2 Performance principles

1. **Measure first.** Use DevTools Performance and Memory, or `performance.mark`/`measure`. Intuition about hot paths is usually wrong.
2. **Do less work.** The fastest code is code that does not run: cache, memoize, lazy-load, virtualize long lists.
3. **Avoid layout thrashing.** Interleaving reads (`offsetHeight`) and writes (`style.width`) forces repeated synchronous layout. Read in one pass, write in the next, or batch with `requestAnimationFrame`.
4. **Batch DOM updates.** Build a `DocumentFragment`, then append once. Each insertion can trigger style and layout work.
5. **Debounce/throttle** scroll, resize, input, and search handlers; mark scroll listeners `passive`.
6. **Split bundles** with dynamic `import()` for routes and heavy features; ship less JavaScript.
7. **Prefer maps for hot lookups** with dynamic keys; objects are fine for fixed shapes.
8. **Avoid accidental retention**: remove listeners, clear intervals, abort fetches, null out large caches, use `WeakMap` for object-keyed data.
9. **Do not micro-optimize** `for` vs `forEach` or `i++` vs `++i`; engines optimize both. Optimize algorithms and I/O.
10. **Keep the main thread free.** Move heavy parsing/crypto to workers; break long tasks with `scheduler.yield()` or chunking.

```js
// Measure a section
performance.mark("start");
doWork();
performance.mark("end");
performance.measure("work", "start", "end");
console.table(performance.getEntriesByName("work"));
```

---

## 24. Cheat Sheets

### 24.1 Choose the right tool

| Task | Use |
| --- | --- |
| Key-value with dynamic keys | `Map` |
| Unique values | `Set` |
| Fixed-shape record | Object literal |
| Ordered list | Array |
| Immutable update | Spread / `toSorted` / `with` |
| Deep copy of plain data | `structuredClone` |
| Iterate values | `for...of` |
| Transform list | `map` |
| Select subset | `filter` |
| Fold to one value | `reduce` |
| Find one item | `find` |
| Test any/all | `some` / `every` |
| Group items | `Object.groupBy` / `Map.groupBy` |
| Lazy sequence | Generator |
| Parallel async | `Promise.all` |
| Tolerate failures | `Promise.allSettled` |
| First success | `Promise.any` |
| Cancel work | `AbortController` |
| Persistent settings | `localStorage` |
| Large local data | IndexedDB |
| HTTP | `fetch` |
| URL building | `URL` + `URLSearchParams` |
| Locale formatting | `Intl` |
| Regex extraction | Named groups + `matchAll` |

### 24.2 Type conversion

| From → To | Code | Note |
| --- | --- | --- |
| String → Number | `Number(s)` / `+s` | Whole string must be numeric |
| String → Integer | `parseInt(s, 10)` | Stops at first invalid char |
| Any → String | `String(x)` / `` `${x}` `` | Explicit and predictable |
| Any → Boolean | `Boolean(x)` / `!!x` | Eight falsy values |
| Number → String (base) | `n.toString(16)` | |
| String → Array | `[...s]` / `s.split("")` | Spread respects code points |
| Array → String | `arr.join(",")` | |
| Object → Array | `Object.entries(o)` | Pairs |
| Array → Object | `Object.fromEntries(pairs)` | |
| Object → JSON | `JSON.stringify(o)` | Drops undefined/functions |
| JSON → Object | `JSON.parse(s)` | May throw |

### 24.3 Console utilities

| Call | Purpose |
| --- | --- |
| `console.log(...)` | General output, supports format tokens |
| `console.table(rows)` | Tabular view of arrays/objects |
| `console.dir(obj, { depth: null })` | Inspect deeply |
| `console.group()` / `groupEnd()` | Nested, collapsible output |
| `console.time(label)` / `timeEnd` | Wall-clock timing |
| `console.count(label)` | Call counter |
| `console.assert(cond, msg)` | Log only when false |
| `console.trace()` | Stack trace at the call site |
| `console.warn` / `error` | Severity styling |

### 24.4 ECMAScript timeline

| Edition | Year | Highlights |
| --- | --- | --- |
| ES5 | 2009 | Strict mode, `JSON`, array extras, getters/setters |
| ES2015 (ES6) | 2015 | `let`/`const`, arrows, classes, modules, promises, generators, `Map`/`Set`, destructuring, spread, template literals, `Symbol`, `Proxy` |
| ES2016 | 2016 | `**`, `includes` |
| ES2017 | 2017 | `async`/`await`, `Object.entries/values`, `padStart/End` |
| ES2018 | 2018 | Object spread, async iteration, `Promise.finally`, named groups |
| ES2019 | 2019 | `flat`/`flatMap`, `Object.fromEntries`, optional `catch` binding |
| ES2020 | 2020 | `?.`, `??`, `BigInt`, dynamic `import`, `Promise.allSettled`, `globalThis` |
| ES2021 | 2021 | Logical assignment, `replaceAll`, `Promise.any`, `WeakRef` |
| ES2022 | 2022 | Top-level `await`, class fields and private `#`, `.at()`, `Object.hasOwn`, error `cause` |
| ES2023 | 2023 | `toSorted`/`toReversed`/`toSpliced`/`with`, `findLast`, hashbang |
| ES2024 | 2024 | `Object.groupBy`, `Promise.withResolvers`, `Array.fromAsync`, `RegExp` `v` flag |
| ES2025 | 2025 | Set methods, iterator helpers, `Promise.try`, `RegExp.escape`, import attributes |

---

## 25. Glossary and Further Reading

| Term | Definition |
| --- | --- |
| **ASI** | Automatic semicolon insertion — the parser inserting `;` at line breaks. |
| **Closure** | A function together with the lexical environment it captured. |
| **Coercion** | Implicit type conversion performed by operators. |
| **CORS** | Cross-Origin Resource Sharing — server headers that relax the same-origin policy. |
| **Debounce** | Delay a call until input stops. |
| **Event loop** | The scheduler that drains task and microtask queues around the call stack. |
| **Hoisting** | Declarations being registered before execution; initialization differs by keyword. |
| **IIFE** | Immediately Invoked Function Expression — a function run at definition. |
| **Immutable** | Data that is never changed in place; updates produce new values. |
| **Iterable** | An object with `Symbol.iterator`; consumable by `for...of` and spread. |
| **JIT** | Just-in-time compilation — optimizing hot code at runtime. |
| **Macrotask** | A task such as a timer or I/O callback, processed one at a time. |
| **Microtask** | A high-priority callback (promise reactions) drained before the next task. |
| **Module** | A file with its own scope, explicit exports/imports, and strict mode. |
| **Mutation** | Changing an object in place. |
| **Polyfill** | Code that implements a newer feature for older engines. |
| **Promise** | A placeholder for a future value that settles once. |
| **Prototype chain** | The linked objects consulted when a property is missing. |
| **Pure function** | Same input, same output, no side effects. |
| **Realm** | A global environment (window, iframe, worker) with its own built-ins. |
| **Serialization** | Converting values to a transport/storage format and back. |
| **Shallow copy** | A copy whose nested objects are still shared. |
| **Structured clone** | The browser/Node algorithm for deep-copying rich values. |
| **TDZ** | Temporal Dead Zone — the span where a `let`/`const` exists but is uninitialized. |
| **Throttle** | Guarantee a maximum call rate. |
| **Transpiler** | A tool that lowers newer syntax for older targets. |
| **Tree shaking** | Dead-code elimination based on static imports. |
| **Truthy / falsy** | Whether a value becomes `true` or `false` in a boolean context. |
| **XSS** | Cross-site scripting — injecting executable content into a page. |

### Further reading

- **MDN Web Docs** — the practical reference for every API in this document.
- **TC39 / ECMA-262** — the normative specification, including proposal stages.
- **JavaScript.info** — structured explanations from basics to internals.
- **Node.js API docs** — server-side modules, streams, and the `node:` namespace.
- **web.dev** — performance, accessibility, and modern browser guidance.
- **Can I Use** — compatibility tables for newer features.

> **Final note.** Depth comes from reading specifications and debugging real programs, not from memorizing syntax. When in doubt: check the return value, check whether it mutates, check what happens with `null`, and check the order of asynchronous work. Those four questions resolve most JavaScript confusion.
