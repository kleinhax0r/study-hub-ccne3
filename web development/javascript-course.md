# JavaScript Course: From Zero to Solid

A self-study course. Each lesson has: **explanation → examples → practice questions → answers at the end of the lesson**.
Try every question yourself *before* checking the answer.

## How to use this course

1. Open your browser, press **F12**, go to the **Console** tab. You can run JS right there.
2. Or install **Node.js** and run files with `node file.js`.
3. Or use a free online playground (e.g. JSFiddle, CodeSandbox, StackBlitz).
4. Type the examples yourself. Don't copy-paste. Your fingers need to learn it.

## Table of Contents

1. Introduction and Setup
2. Variables and Data Types
3. Operators
4. Strings
5. Conditionals
6. Loops
7. Functions
8. Arrays
9. Objects
10. Array Methods (map, filter, reduce)
11. ES6+ Features
12. The DOM
13. Events
14. Asynchronous JavaScript
15. Error Handling
16. Modules
17. Classes and OOP
18. Final Project Ideas and Final Exam

---

# Lesson 1: Introduction and Setup

JavaScript (JS) is the language of the web. It runs in browsers (front end) and on servers (Node.js). It makes pages interactive.

```js
console.log("Hello, world!");
```

`console.log()` prints something to the console. You will use it constantly.

**Comments**

```js
// single line comment
/* multi
   line comment */
```

**Semicolons** are optional in most cases, but we will use them for clarity.

## Practice

1. What does `console.log("Hi")` do?
2. Name two places JavaScript can run.
3. Write a program that prints your name.

<details>
<summary>Answers</summary>

1. Prints `Hi` to the console.
2. Browser and Node.js.
3. `console.log("Haxor");`

</details>

---

# Lesson 2: Variables and Data Types

## Declaring variables

```js
let age = 19;          // can be reassigned
const name = "Haxor";  // cannot be reassigned
var old = "avoid";     // old style, avoid it
```

**Rule of thumb:** use `const` by default. Use `let` when the value must change. Avoid `var`.

## Data types

| Type | Example | Notes |
|---|---|---|
| Number | `42`, `3.14` | integers and decimals are both Number |
| String | `"hello"` | text |
| Boolean | `true`, `false` | |
| Undefined | `undefined` | declared but no value |
| Null | `null` | intentionally empty |
| BigInt | `123n` | very large integers |
| Symbol | `Symbol("id")` | unique identifiers |
| Object | `{}`, `[]` | arrays and functions are objects too |

```js
typeof 42;          // "number"
typeof "hi";        // "string"
typeof true;        // "boolean"
typeof undefined;   // "undefined"
typeof null;        // "object"  (famous historical bug!)
typeof [];          // "object"
```

## Naming rules

- Start with a letter, `_` or `$`.
- Case sensitive: `age` and `Age` are different.
- Use **camelCase**: `myVariableName`.

## Type conversion

```js
Number("42");     // 42
Number("abc");    // NaN (Not a Number)
String(123);      // "123"
Boolean(0);       // false
Boolean("hi");    // true
parseInt("42px"); // 42
parseFloat("3.5kg"); // 3.5
```

**Falsy values** (convert to `false`): `false`, `0`, `""`, `null`, `undefined`, `NaN`. Everything else is truthy.

## Practice

1. What is the difference between `let` and `const`?
2. What does `typeof null` return?
3. What is the result of `Number("abc")`?
4. Which of these are falsy: `0`, `"0"`, `[]`, `""`, `null`?
5. Declare a constant `PI` equal to 3.14159 and a variable `radius` equal to 5. Compute the area of a circle and print it.

<details>
<summary>Answers</summary>

1. `let` can be reassigned, `const` cannot.
2. `"object"` (a historical bug in the language).
3. `NaN`.
4. `0`, `""`, `null`. (`"0"` and `[]` are truthy.)
5.
```js
const PI = 3.14159;
let radius = 5;
console.log(PI * radius * radius); // 78.53975
```

</details>

---

# Lesson 3: Operators

## Arithmetic

```js
5 + 2;   // 7
5 - 2;   // 3
5 * 2;   // 10
5 / 2;   // 2.5
5 % 2;   // 1  (remainder)
5 ** 2;  // 25 (power)
```

## Assignment

```js
let x = 10;
x += 5;  // x = x + 5  -> 15
x -= 3;  // 12
x *= 2;  // 24
x++;     // 25
x--;     // 24
```

## Comparison

```js
5 == "5";   // true  (loose, converts types)
5 === "5";  // false (strict, checks type too)
5 != "5";   // false
5 !== "5";  // true
5 > 3;  5 >= 5;  5 < 3;  5 <= 5;
```

**Always use `===` and `!==`.** Loose equality causes confusing bugs.

## Logical

```js
true && false;  // false (AND)
true || false;  // true  (OR)
!true;          // false (NOT)
```

## Modern operators

```js
// Nullish coalescing: use right side only if left is null/undefined
const username = null;
console.log(username ?? "Guest");  // "Guest"

// Optional chaining: safe property access
const user = {};
console.log(user.address?.city);   // undefined, no error

// Ternary
const age = 20;
const status = age >= 18 ? "adult" : "minor";
```

## Practice

1. What is `10 % 3`?
2. Difference between `==` and `===`?
3. What does `0 || "default"` return? What does `0 ?? "default"` return?
4. Use a ternary to set `result` to `"pass"` if `score >= 50`, otherwise `"fail"`.

<details>
<summary>Answers</summary>

1. `1`.
2. `==` converts types before comparing, `===` does not.
3. `"default"` and `0`. (`||` treats `0` as falsy; `??` only checks null/undefined.)
4. `const result = score >= 50 ? "pass" : "fail";`

</details>

---

# Lesson 4: Strings

```js
const s = "Hello, World";
s.length;              // 12
s[0];                  // "H"
s.toUpperCase();       // "HELLO, WORLD"
s.toLowerCase();
s.includes("World");   // true
s.indexOf("o");        // 4
s.slice(0, 5);         // "Hello"
s.replace("World", "JS"); // "Hello, JS"
s.split(", ");         // ["Hello", "World"]
"  hi  ".trim();       // "hi"
"ab".repeat(3);        // "ababab"
s.startsWith("Hell");  // true
```

Strings are **immutable**: methods return a new string, they don't change the original.

## Template literals

Use backticks to embed values:

```js
const name = "Haxor";
const age = 19;
console.log(`My name is ${name} and I am ${age}.`);
console.log(`2 + 2 = ${2 + 2}`);
```

Multi-line strings also work with backticks.

## Practice

1. How do you get the last character of a string `s`?
2. What does `"a-b-c".split("-")` return?
3. Use a template literal to print `Total: 30` given `price = 10` and `qty = 3`.
4. Write code to check if the string `"JavaScript"` contains `"Script"`.

<details>
<summary>Answers</summary>

1. `s[s.length - 1]` or `s.at(-1)`.
2. `["a", "b", "c"]`.
3. `` console.log(`Total: ${price * qty}`); ``
4. `"JavaScript".includes("Script"); // true`

</details>

---

# Lesson 5: Conditionals

## if / else

```js
const score = 75;

if (score >= 90) {
  console.log("A");
} else if (score >= 70) {
  console.log("B");
} else {
  console.log("C or below");
}
```

## switch

```js
const day = "Mon";
switch (day) {
  case "Mon":
    console.log("Start of week");
    break;
  case "Fri":
    console.log("Almost weekend");
    break;
  default:
    console.log("Regular day");
}
```

Don't forget `break`, otherwise execution "falls through" to the next case.

## Practice

1. Write an `if` statement that prints `"even"` or `"odd"` for a number `n`.
2. What happens if you forget `break` in a `switch`?
3. Write a FizzBuzz check for one number `n`: print "Fizz" if divisible by 3, "Buzz" if by 5, "FizzBuzz" if both, else the number.

<details>
<summary>Answers</summary>

1.
```js
if (n % 2 === 0) console.log("even");
else console.log("odd");
```
2. It continues running the following cases until it hits a `break` or the end.
3.
```js
if (n % 15 === 0) console.log("FizzBuzz");
else if (n % 3 === 0) console.log("Fizz");
else if (n % 5 === 0) console.log("Buzz");
else console.log(n);
```

</details>

---

# Lesson 6: Loops

## for

```js
for (let i = 0; i < 5; i++) {
  console.log(i); // 0 1 2 3 4
}
```

## while and do...while

```js
let n = 0;
while (n < 3) {
  console.log(n);
  n++;
}

do {
  console.log("runs at least once");
} while (false);
```

## for...of (values) and for...in (keys)

```js
const fruits = ["apple", "banana", "mango"];

for (const f of fruits) {
  console.log(f);
}

const person = { name: "Haxor", age: 19 };
for (const key in person) {
  console.log(key, person[key]);
}
```

Use `for...of` for arrays. Avoid `for...in` on arrays.

## break and continue

```js
for (let i = 0; i < 10; i++) {
  if (i === 3) continue; // skip 3
  if (i === 6) break;    // stop at 6
  console.log(i);
}
```

## Practice

1. Print numbers 1 to 10.
2. Sum all numbers from 1 to 100.
3. Print only the even numbers from 1 to 20.
4. Loop through `["a", "b", "c"]` and print each with its index.

<details>
<summary>Answers</summary>

1. `for (let i = 1; i <= 10; i++) console.log(i);`
2.
```js
let sum = 0;
for (let i = 1; i <= 100; i++) sum += i;
console.log(sum); // 5050
```
3. `for (let i = 2; i <= 20; i += 2) console.log(i);`
4.
```js
const arr = ["a", "b", "c"];
for (const [i, v] of arr.entries()) console.log(i, v);
```

</details>

---

# Lesson 7: Functions

Functions are reusable blocks of code. They are the heart of JavaScript.

## Function declaration

```js
function greet(name) {
  return `Hello, ${name}!`;
}
console.log(greet("Haxor"));
```

Declarations are **hoisted**: you can call them before they appear in the file.

## Function expression

```js
const add = function (a, b) {
  return a + b;
};
```

## Arrow functions

```js
const add = (a, b) => a + b;
const square = x => x * x;           // one param, no parens needed
const sayHi = () => console.log("Hi");
const makeObj = () => ({ a: 1 });    // wrap object in parens
```

Arrow functions are shorter and don't have their own `this` (more on that later).

## Parameters

```js
// Default parameters
function power(base, exp = 2) {
  return base ** exp;
}
power(3);     // 9
power(3, 3);  // 27

// Rest parameters: collect extra args into an array
function sum(...nums) {
  return nums.reduce((a, b) => a + b, 0);
}
sum(1, 2, 3, 4); // 10
```

## Return values

A function without `return` returns `undefined`. Code after `return` never runs.

## Scope

```js
const globalVar = "I'm global";

function test() {
  const localVar = "I'm local";
  console.log(globalVar); // works
}
// console.log(localVar); // ReferenceError

if (true) {
  let blockScoped = 1;   // exists only inside this block
}
```

- `let` and `const` are **block scoped**.
- `var` is **function scoped** (a source of bugs).

## Closures

A function that remembers the variables from where it was created.

```js
function makeCounter() {
  let count = 0;
  return function () {
    count++;
    return count;
  };
}

const counter = makeCounter();
counter(); // 1
counter(); // 2
```

`count` is private. Nothing outside can touch it, but the inner function still can.

## Higher-order functions

Functions that take or return other functions.

```js
function repeat(n, action) {
  for (let i = 0; i < n; i++) action(i);
}
repeat(3, i => console.log("Round", i));
```

## Callbacks

```js
setTimeout(() => console.log("after 1 second"), 1000);
```

## Practice

1. Write a function `isEven(n)` that returns `true` or `false`.
2. Convert this to an arrow function: `function double(x) { return x * 2; }`
3. Write `greet(name = "stranger")` that returns `"Hello, <name>"`.
4. Write a function `max(...nums)` that returns the largest number (without using `Math.max`).
5. What does this print and why?
```js
function outer() {
  let x = 10;
  function inner() { return x; }
  x = 20;
  return inner;
}
console.log(outer()());
```
6. Write `makeMultiplier(n)` that returns a function multiplying its input by `n`.

<details>
<summary>Answers</summary>

1. `const isEven = n => n % 2 === 0;`
2. `const double = x => x * 2;`
3. `const greet = (name = "stranger") => \`Hello, ${name}\`;`
4.
```js
function max(...nums) {
  let best = nums[0];
  for (const n of nums) if (n > best) best = n;
  return best;
}
```
5. It prints `20`. The closure holds a reference to the variable `x`, not a copy of its old value.
6.
```js
const makeMultiplier = n => x => x * n;
const triple = makeMultiplier(3);
triple(5); // 15
```

</details>

---

# Lesson 8: Arrays

```js
const nums = [10, 20, 30];
nums[0];        // 10
nums.length;    // 3
nums[nums.length - 1]; // 30
nums.at(-1);    // 30
```

## Modifying

```js
nums.push(40);      // add to end
nums.pop();         // remove from end
nums.unshift(0);    // add to start
nums.shift();       // remove from start
nums.splice(1, 1);  // remove 1 item at index 1
nums.splice(1, 0, 99); // insert 99 at index 1
```

## Searching

```js
nums.includes(20);   // true
nums.indexOf(20);    // index or -1
nums.find(n => n > 15);       // first match
nums.findIndex(n => n > 15);  // its index
```

## Other useful ones

```js
nums.slice(1, 3);        // copy part, doesn't modify
nums.concat([5, 6]);     // join arrays
nums.join("-");          // "10-20-30"
nums.reverse();          // reverses in place
nums.sort((a, b) => a - b); // numeric sort (default sort is alphabetical!)
Array.isArray(nums);     // true
```

## Spread and destructuring

```js
const a = [1, 2];
const b = [...a, 3, 4];      // [1, 2, 3, 4]

const [first, second, ...rest] = [10, 20, 30, 40];
// first=10, second=20, rest=[30, 40]
```

## Practice

1. Create an array of 5 numbers and print the last one.
2. Remove the first element and add `100` to the end.
3. Why does `[10, 9, 1].sort()` give `[1, 10, 9]`?
4. Combine `[1,2]` and `[3,4]` into one array using spread.
5. Swap two variables `a` and `b` using destructuring.

<details>
<summary>Answers</summary>

1. `const arr = [1,2,3,4,5]; console.log(arr.at(-1));`
2. `arr.shift(); arr.push(100);`
3. Default sort converts items to strings and compares alphabetically. Use `sort((a, b) => a - b)`.
4. `const c = [...[1, 2], ...[3, 4]];`
5. `[a, b] = [b, a];`

</details>

---

# Lesson 9: Objects

```js
const person = {
  name: "Haxor",
  age: 19,
  skills: ["JS", "VHDL"],
  greet() {
    return `Hi, I'm ${this.name}`;
  }
};

person.name;          // dot access
person["age"];        // bracket access
person.city = "Beirut"; // add property
delete person.city;   // remove property
person.greet();
```

## Useful object tools

```js
Object.keys(person);     // ["name", "age", ...]
Object.values(person);
Object.entries(person);  // [["name","Haxor"], ...]
"name" in person;        // true

// Copy and merge
const copy = { ...person };
const merged = { ...person, age: 20 }; // overrides age

// Destructuring
const { name, age } = person;
const { name: fullName } = person;     // rename
const { country = "Unknown" } = person; // default
```

## `this`

Inside a regular method, `this` is the object that called it. Arrow functions do **not** have their own `this`, so don't use them as object methods.

## JSON

```js
const text = JSON.stringify({ a: 1, b: [2, 3] }); // object -> string
const obj = JSON.parse(text);                      // string -> object
```

## Reference vs value

```js
const a = { x: 1 };
const b = a;
b.x = 99;
console.log(a.x); // 99, same object!
```

Objects and arrays are copied by **reference**. Use spread `{...a}` for a shallow copy or `structuredClone(a)` for a deep copy.

## Practice

1. Create an object `car` with `brand`, `year`, and a method `describe()` returning a string.
2. Loop over the keys and values of `car`.
3. What does `const b = a` do when `a` is an object?
4. Use destructuring to pull `brand` and `year` out of `car`.
5. Convert an object to JSON and back.

<details>
<summary>Answers</summary>

1.
```js
const car = {
  brand: "Toyota",
  year: 2020,
  describe() { return `${this.brand} (${this.year})`; }
};
```
2. `for (const [k, v] of Object.entries(car)) console.log(k, v);`
3. It copies the reference, so both variables point to the same object.
4. `const { brand, year } = car;`
5. `JSON.parse(JSON.stringify(car));`

</details>

---

# Lesson 10: Array Methods (map, filter, reduce)

These are the most important tools for working with data in modern JS.

```js
const nums = [1, 2, 3, 4, 5];

// forEach: do something for each item (returns nothing)
nums.forEach(n => console.log(n));

// map: transform every item -> new array
nums.map(n => n * 2);          // [2, 4, 6, 8, 10]

// filter: keep items that pass a test -> new array
nums.filter(n => n % 2 === 0); // [2, 4]

// reduce: combine everything into one value
nums.reduce((acc, n) => acc + n, 0); // 15

// some / every
nums.some(n => n > 4);   // true (at least one)
nums.every(n => n > 0);  // true (all)

// find
nums.find(n => n > 3);   // 4
```

## Chaining

```js
const result = nums
  .filter(n => n % 2 === 1)  // [1, 3, 5]
  .map(n => n * 10)          // [10, 30, 50]
  .reduce((a, b) => a + b, 0); // 90
```

## Example with objects

```js
const students = [
  { name: "Ali", grade: 80 },
  { name: "Sara", grade: 95 },
  { name: "Omar", grade: 60 }
];

const passed = students.filter(s => s.grade >= 70);
const names = students.map(s => s.name);
const average = students.reduce((sum, s) => sum + s.grade, 0) / students.length;
```

## Practice

1. Given `[1,2,3,4]`, produce `[1,4,9,16]`.
2. Given `["a","bb","ccc"]`, produce an array of their lengths.
3. Given numbers 1 to 10, get the sum of the even ones.
4. Using the `students` array, get the name of the top student.
5. What is the difference between `map` and `forEach`?

<details>
<summary>Answers</summary>

1. `[1,2,3,4].map(n => n * n)`
2. `["a","bb","ccc"].map(s => s.length)` gives `[1, 2, 3]`
3.
```js
Array.from({ length: 10 }, (_, i) => i + 1)
  .filter(n => n % 2 === 0)
  .reduce((a, b) => a + b, 0); // 30
```
4.
```js
students.reduce((best, s) => s.grade > best.grade ? s : best).name; // "Sara"
```
5. `map` returns a new array of transformed values; `forEach` returns nothing and is only for side effects.

</details>

---

# Lesson 11: ES6+ Features Recap

Things you've partly seen, collected in one place:

| Feature | Example |
|---|---|
| `let` / `const` | `const x = 1;` |
| Arrow functions | `x => x * 2` |
| Template literals | `` `Hi ${name}` `` |
| Destructuring | `const {a, b} = obj;` |
| Spread / rest | `[...arr]`, `(...args)` |
| Default params | `function f(x = 1) {}` |
| Optional chaining | `obj?.a?.b` |
| Nullish coalescing | `x ?? "default"` |
| Modules | `import` / `export` |
| Classes | `class A {}` |
| Promises, async/await | see Lesson 14 |
| `Map` and `Set` | below |

## Set (unique values)

```js
const s = new Set([1, 2, 2, 3]);
s.size;       // 3
s.add(4);
s.has(2);     // true
[...s];       // [1, 2, 3, 4]

// Remove duplicates from an array:
const unique = [...new Set([1, 1, 2, 3, 3])];
```

## Map (key-value, any key type)

```js
const m = new Map();
m.set("a", 1);
m.set("b", 2);
m.get("a");   // 1
m.has("b");   // true
m.size;       // 2
for (const [k, v] of m) console.log(k, v);
```

## Practice

1. Remove duplicates from `[5, 5, 6, 7, 7]`.
2. Count how many times each letter appears in `"banana"` using a `Map` or object.
3. What does `obj?.a?.b` prevent?

<details>
<summary>Answers</summary>

1. `[...new Set([5,5,6,7,7])]` gives `[5, 6, 7]`
2.
```js
const counts = {};
for (const ch of "banana") counts[ch] = (counts[ch] || 0) + 1;
// { b: 1, a: 3, n: 2 }
```
3. It prevents a `TypeError` when something in the chain is `null` or `undefined`; it returns `undefined` instead.

</details>

---

# Lesson 12: The DOM

The **DOM** (Document Object Model) is how JS sees and changes a web page.

Create `index.html`:

```html
<!DOCTYPE html>
<html>
<body>
  <h1 id="title">Hello</h1>
  <button id="btn">Click me</button>
  <ul id="list"></ul>
  <script src="script.js"></script>
</body>
</html>
```

## Selecting elements

```js
const title = document.getElementById("title");
const btn = document.querySelector("#btn");       // CSS selector, first match
const items = document.querySelectorAll("li");    // all matches
```

## Changing things

```js
title.textContent = "New title";
title.style.color = "red";
title.classList.add("highlight");
title.classList.toggle("hidden");
title.setAttribute("data-x", "5");
```

## Creating and adding elements

```js
const li = document.createElement("li");
li.textContent = "New item";
document.querySelector("#list").appendChild(li);
```

Prefer `textContent` over `innerHTML` when inserting user-provided text. `innerHTML` can open you to XSS attacks.

## Practice

1. Select an element with id `"title"` and change its text.
2. Create a new `<li>` and add it to a list.
3. Why prefer `textContent` over `innerHTML` for user input?

<details>
<summary>Answers</summary>

1. `document.getElementById("title").textContent = "Changed";`
2. See the `createElement` example above.
3. `innerHTML` parses HTML, so malicious input could inject scripts (XSS). `textContent` treats it purely as text.

</details>

---

# Lesson 13: Events

```js
const btn = document.querySelector("#btn");

btn.addEventListener("click", (event) => {
  console.log("Clicked!", event);
});
```

Common events: `click`, `input`, `change`, `submit`, `keydown`, `keyup`, `mouseover`, `DOMContentLoaded`, `scroll`.

## Forms

```js
const form = document.querySelector("form");
form.addEventListener("submit", (e) => {
  e.preventDefault();  // stop page reload
  const value = document.querySelector("#name").value;
  console.log(value);
});
```

## Event delegation

Instead of adding a listener to every item, add one to the parent:

```js
document.querySelector("#list").addEventListener("click", (e) => {
  if (e.target.matches("li")) {
    e.target.classList.toggle("done");
  }
});
```

This also works for items added later.

## Mini project: counter

```html
<button id="minus">-</button>
<span id="count">0</span>
<button id="plus">+</button>
<script>
  let count = 0;
  const display = document.querySelector("#count");
  document.querySelector("#plus").addEventListener("click", () => {
    count++;
    display.textContent = count;
  });
  document.querySelector("#minus").addEventListener("click", () => {
    count--;
    display.textContent = count;
  });
</script>
```

## Practice

1. What does `e.preventDefault()` do on a form submit?
2. Build a button that changes the page background color on click.
3. What is event delegation and why is it useful?

<details>
<summary>Answers</summary>

1. Stops the browser's default behavior (reloading/submitting the page).
2.
```js
btn.addEventListener("click", () => {
  document.body.style.background = "lightblue";
});
```
3. Attaching one listener to a parent to handle events from its children. It's efficient and handles dynamically added elements.

</details>

---

# Lesson 14: Asynchronous JavaScript

JS is **single-threaded** but doesn't block while waiting, thanks to the **event loop**.

```js
console.log("1");
setTimeout(() => console.log("2"), 0);
console.log("3");
// Output: 1, 3, 2
```

Even with 0 ms, the timeout callback waits until the current code finishes.

## Promises

A promise is a value that will exist in the future. States: **pending → fulfilled** or **rejected**.

```js
const wait = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

wait(1000)
  .then(() => console.log("1 second passed"))
  .catch(err => console.error(err))
  .finally(() => console.log("done"));
```

## async / await

Makes async code look synchronous.

```js
async function main() {
  console.log("start");
  await wait(1000);
  console.log("after 1 second");
}
main();
```

## fetch (getting data from the internet)

```js
async function getUser() {
  try {
    const res = await fetch("https://jsonplaceholder.typicode.com/users/1");
    if (!res.ok) throw new Error("HTTP " + res.status);
    const data = await res.json();
    console.log(data.name);
  } catch (err) {
    console.error("Failed:", err);
  }
}
getUser();
```

## Running in parallel

```js
const [a, b] = await Promise.all([
  fetch(url1).then(r => r.json()),
  fetch(url2).then(r => r.json())
]);
```

`Promise.all` fails if any promise fails; `Promise.allSettled` waits for all regardless.

## Practice

1. What is the output order?
```js
console.log("A");
setTimeout(() => console.log("B"), 0);
Promise.resolve().then(() => console.log("C"));
console.log("D");
```
2. Rewrite `wait(500).then(() => console.log("hi"))` using `async/await`.
3. Why do we wrap `await` calls in `try/catch`?
4. Fetch `https://jsonplaceholder.typicode.com/todos/1` and print its `title`.

<details>
<summary>Answers</summary>

1. `A, D, C, B`. Promise callbacks (microtasks) run before timer callbacks (macrotasks).
2.
```js
(async () => {
  await wait(500);
  console.log("hi");
})();
```
3. To catch rejected promises/errors (network failures etc.), otherwise they are unhandled.
4.
```js
const res = await fetch("https://jsonplaceholder.typicode.com/todos/1");
const todo = await res.json();
console.log(todo.title);
```

</details>

---

# Lesson 15: Error Handling

```js
try {
  JSON.parse("{ bad json");
} catch (err) {
  console.error("Something went wrong:", err.message);
} finally {
  console.log("Always runs");
}
```

## Throwing errors

```js
function divide(a, b) {
  if (b === 0) throw new Error("Cannot divide by zero");
  return a / b;
}

try {
  divide(5, 0);
} catch (e) {
  console.log(e.message);
}
```

Common error types: `Error`, `TypeError`, `ReferenceError`, `SyntaxError`, `RangeError`.

## Debugging tips

- `console.log`, `console.table`, `console.error`
- The `debugger;` statement pauses code in browser DevTools
- Read the error message and the line number. They are usually helpful.

## Practice

1. What does `finally` do?
2. Write `safeParse(str)` that returns the parsed JSON or `null` if invalid.
3. What's the difference between a `TypeError` and a `ReferenceError`?

<details>
<summary>Answers</summary>

1. Runs regardless of whether an error occurred.
2.
```js
function safeParse(str) {
  try { return JSON.parse(str); }
  catch { return null; }
}
```
3. `ReferenceError`: variable doesn't exist. `TypeError`: wrong type of value used (e.g. calling `undefined()`).

</details>

---

# Lesson 16: Modules

Split code into files.

**math.js**
```js
export const PI = 3.14159;
export function add(a, b) { return a + b; }
export default function multiply(a, b) { return a * b; }
```

**main.js**
```js
import multiply, { PI, add } from "./math.js";
console.log(add(2, 3), multiply(2, 3), PI);
```

In HTML: `<script type="module" src="main.js"></script>`

- **Named exports**: many per file, imported with `{ }`.
- **Default export**: one per file, imported without braces.

## npm basics (Node.js)

```bash
npm init -y          # create package.json
npm install lodash   # install a package
```

```js
import _ from "lodash";
```

## Practice

1. Difference between named and default exports?
2. Write a module exporting a function `square` and import it elsewhere.

<details>
<summary>Answers</summary>

1. A file can have many named exports (imported by name in braces) but only one default export (imported under any name).
2. `export const square = x => x * x;` then `import { square } from "./file.js";`

</details>

---

# Lesson 17: Classes and OOP

```js
class Animal {
  constructor(name) {
    this.name = name;
  }
  speak() {
    return `${this.name} makes a sound.`;
  }
}

class Dog extends Animal {
  constructor(name, breed) {
    super(name);          // call parent constructor
    this.breed = breed;
  }
  speak() {
    return `${this.name} barks.`;
  }
}

const d = new Dog("Rex", "Husky");
d.speak(); // "Rex barks."
```

## Getters, setters, static, private

```js
class Account {
  #balance = 0;                  // private field

  static bank = "JS Bank";       // belongs to the class

  deposit(amount) {
    if (amount <= 0) throw new Error("Invalid amount");
    this.#balance += amount;
  }

  get balance() {                // read like a property
    return this.#balance;
  }
}

const acc = new Account();
acc.deposit(100);
console.log(acc.balance);   // 100
// acc.#balance            // SyntaxError, private
```

## Prototypes (under the hood)

Classes are "syntactic sugar" over prototypes. Every object has a hidden link to another object (its prototype) from which it inherits properties. That's how `[].map` works: `map` lives on `Array.prototype`.

## Practice

1. Create a class `Rectangle` with `width`, `height` and a method `area()`.
2. Create `Square` that extends `Rectangle` and takes one `side` argument.
3. What does `super()` do?

<details>
<summary>Answers</summary>

1.
```js
class Rectangle {
  constructor(w, h) { this.width = w; this.height = h; }
  area() { return this.width * this.height; }
}
```
2.
```js
class Square extends Rectangle {
  constructor(side) { super(side, side); }
}
```
3. Calls the parent class constructor; required in a child constructor before using `this`.

</details>

---

# Lesson 18: Final Exam and Projects

## Part A: Multiple choice

**1.** Which keyword declares a variable that cannot be reassigned?
a) `var` b) `let` c) `const` d) `static`

**2.** What is `typeof []`?
a) `"array"` b) `"object"` c) `"list"` d) `"undefined"`

**3.** What does `[1,2,3].map(x => x * 2)` return?
a) `6` b) `[1,2,3]` c) `[2,4,6]` d) `undefined`

**4.** Which is a falsy value?
a) `"false"` b) `[]` c) `0` d) `{}`

**5.** What is the output of `console.log(1 + "2")`?
a) `3` b) `"12"` c) `NaN` d) error

**6.** What does `await` do?
a) Makes code run faster b) Pauses the async function until the promise settles c) Creates a promise d) Blocks the whole program

**7.** `===` vs `==`?
a) Same b) `===` checks type and value c) `==` is stricter d) `===` is deprecated

**8.** What does `arr.filter(...)` return?
a) A single value b) A new array c) Nothing d) The same array modified

**9.** Which method adds an item to the end of an array?
a) `push` b) `pop` c) `shift` d) `unshift`

**10.** What does `e.preventDefault()` do?
a) Deletes the event b) Stops the default browser action c) Stops all JS d) Reloads the page

<details>
<summary>Answers</summary>

1. c  2. b  3. c  4. c  5. b  6. b  7. b  8. b  9. a  10. b

</details>

## Part B: Output prediction

What does each print?

```js
// 1
console.log(typeof null);

// 2
console.log([1, 2, 3].includes("2"));

// 3
const a = [1, 2, 3];
const b = a;
b.push(4);
console.log(a.length);

// 4
console.log(0.1 + 0.2 === 0.3);

// 5
for (var i = 0; i < 3; i++) {
  setTimeout(() => console.log(i), 0);
}

// 6
for (let j = 0; j < 3; j++) {
  setTimeout(() => console.log(j), 0);
}
```

<details>
<summary>Answers</summary>

1. `"object"`
2. `false` (`includes` uses strict equality; `"2"` is not `2`)
3. `4` (same array by reference)
4. `false` (floating point precision: `0.1 + 0.2` is `0.30000000000000004`)
5. `3 3 3` (`var` is function scoped, one shared `i`)
6. `0 1 2` (`let` creates a new `j` per iteration)

</details>

## Part C: Coding challenges

1. **Reverse a string**: write `reverse(str)`.
2. **Palindrome**: write `isPalindrome(str)` ignoring case and spaces.
3. **Count vowels** in a string.
4. **Find the largest number** in an array without `Math.max`.
5. **FizzBuzz** from 1 to 100.
6. **Flatten** `[1, [2, [3, [4]]]]` into `[1,2,3,4]` (try without `.flat`).
7. **Group by**: given a list of people with `age`, group them into `{ adults: [], minors: [] }`.
8. **Debounce**: write a function that delays calling another function until the user stops triggering it for N ms.

<details>
<summary>Sample solutions</summary>

```js
// 1
const reverse = s => [...s].reverse().join("");

// 2
const isPalindrome = s => {
  const clean = s.toLowerCase().replace(/\s+/g, "");
  return clean === reverse(clean);
};

// 3
const countVowels = s => [...s.toLowerCase()].filter(c => "aeiou".includes(c)).length;

// 4
const largest = arr => arr.reduce((m, n) => (n > m ? n : m));

// 5
for (let i = 1; i <= 100; i++) {
  console.log(i % 15 === 0 ? "FizzBuzz" : i % 3 === 0 ? "Fizz" : i % 5 === 0 ? "Buzz" : i);
}

// 6
const flatten = arr =>
  arr.reduce((acc, x) => acc.concat(Array.isArray(x) ? flatten(x) : x), []);

// 7
const group = people => ({
  adults: people.filter(p => p.age >= 18),
  minors: people.filter(p => p.age < 18)
});

// 8
function debounce(fn, ms) {
  let timer;
  return (...args) => {
    clearTimeout(timer);
    timer = setTimeout(() => fn(...args), ms);
  };
}
```

</details>

## Part D: Project ideas (build these!)

1. **To-do list**: add, delete, mark done. Save to `localStorage`.
2. **Calculator**: buttons, display, basic operations.
3. **Weather app**: fetch from a free weather API and show results.
4. **Quiz app**: questions array, score tracking, final result.
5. **Number guessing game**.
6. **Expense tracker** with totals by category.
7. **Memory card game**.

---

# Appendix A: Common Mistakes

- Using `==` instead of `===`.
- Forgetting `await` (you get a Promise instead of the value).
- Modifying an object thinking you copied it.
- `.sort()` on numbers without a compare function.
- Using `var` in loops with async callbacks.
- Using arrow functions as object methods when you need `this`.
- Not handling errors in `fetch` (it only rejects on network failure, not on HTTP 404/500; check `res.ok`).

# Appendix B: What to Learn Next

1. **HTML and CSS** if you haven't already (JS works on top of them).
2. **Git and GitHub** for saving and sharing your code.
3. **TypeScript**: JS with types, widely used in industry.
4. **A framework**: React is the most popular; Vue and Svelte are great too.
5. **Node.js and Express** for back-end development.
6. **Testing** with Jest or Vitest.
7. **Data structures and algorithms** for problem solving.

# Appendix C: Study Plan (6 weeks)

| Week | Lessons | Goal |
|---|---|---|
| 1 | 1 to 4 | Variables, types, operators, strings |
| 2 | 5 to 7 | Conditionals, loops, functions |
| 3 | 8 to 10 | Arrays, objects, array methods |
| 4 | 11 to 13 | ES6+, DOM, events + build the counter and to-do app |
| 5 | 14 to 16 | Async, errors, modules + build the weather app |
| 6 | 17 to 18 | Classes, final exam, one bigger project |

**Daily habit:** 1 hour. 20 min reading, 40 min typing code. Build something every week. Reading alone will not make you a developer; writing code will.

Good luck, Haxor. 🚀
