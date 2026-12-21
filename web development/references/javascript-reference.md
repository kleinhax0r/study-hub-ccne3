# JavaScript Reference — Language, Built-ins, DOM, and Web APIs

> JavaScript **is** function-based, but most "functions" are actually **methods on objects**
> (`Array.prototype.map`, `String.prototype.slice`, …). This file covers the language itself,
> the standard library, the DOM, and the browser APIs you'll touch daily.

---

## 1. Language Fundamentals

### Declarations & types
```js
var x = 1;        // function-scoped, hoisted, avoid
let y = 2;        // block-scoped, reassignable
const z = 3;      // block-scoped, no reassignment
```
Primitive types: `undefined`, `null`, `boolean`, `number`, `bigint`, `string`, `symbol`.
Everything else is an `object` (including arrays and functions).
Checks: `typeof`, `instanceof`, `Array.isArray()`, `Object.prototype.toString.call()`.

### Operators
- Arithmetic: `+ - * / % **`
- Assignment: `= += -= *= /= %= **= &&= ||= ??=`
- Comparison: `== != === !== < > <= >=`
- Logical: `&& || ! ??`
- Bitwise: `& | ^ ~ << >> >>>`
- Others: `? :` (ternary), `?.` (optional chaining), `??` (nullish), `...` (spread/rest),
  `in`, `delete`, `void`, `typeof`, `instanceof`, `new`, `yield`, `await`, `,`.

### Falsy values
`false`, `0`, `-0`, `0n`, `""`, `null`, `undefined`, `NaN`. Everything else is truthy.

### Control flow
`if / else if / else`, `switch / case / default`, `for`, `for...in`, `for...of`,
`while`, `do...while`, `break`, `continue`, labels, `try / catch / finally`, `throw`,
`return`, `with` (forbidden in strict mode).

## 2. Function Forms

```js
function named(a, b = 1) { return a + b; }     // declaration (hoisted)
const expr = function (a) { return a; };        // expression
const arrow = (a) => a * 2;                     // arrow (no own this/arguments)
(function () { /* IIFE */ })();
async function load() { await fetch(url); }     // async
function* gen() { yield 1; yield 2; }           // generator
```
- `arguments` — array-like of all args (not in arrow functions).
- Rest params `(...args)`, spread `fn(...arr)`.
- `this` — depends on call site: method, `call`/`apply`/`bind`, `new`, arrow (lexical).
- Closures — functions capture their defining scope.
- Default params, destructured params, `new.target`, `Function.prototype.length/name`.
- `fn.call(thisArg, ...args)`, `fn.apply(thisArg, argsArray)`, `fn.bind(thisArg)`.

## 3. Global Functions

| Function | What it does |
|---|---|
| `parseInt(str, radix)` | Parse integer. |
| `parseFloat(str)` | Parse float. |
| `isNaN(v)` / `Number.isNaN(v)` | NaN check (coercing vs strict). |
| `isFinite(v)` / `Number.isFinite(v)` | Finite check. |
| `encodeURI()` / `decodeURI()` | Encode/decode a full URI. |
| `encodeURIComponent()` / `decodeURIComponent()` | Encode/decode a URI component. |
| `eval(code)` | Execute string as code (avoid). |
| `structuredClone(obj)` | Deep clone with cycles/typed arrays. |
| `atob()` / `btoa()` | Base64 decode / encode. |
| `setTimeout(fn, ms)` / `clearTimeout(id)` | Run once later. |
| `setInterval(fn, ms)` / `clearInterval(id)` | Run repeatedly. |
| `queueMicrotask(fn)` | Queue a microtask. |
| `requestAnimationFrame(fn)` / `cancelAnimationFrame(id)` | Next paint frame. |
| `requestIdleCallback(fn)` / `cancelIdleCallback(id)` | Idle-time work. |
| `fetch(url, opts)` | HTTP request → `Promise<Response>`. |
| `alert()`, `confirm()`, `prompt()` | Browser dialogs. |
| `console.log/info/warn/error/debug/table/dir/group/time/trace/assert/count` | Dev console. |

## 4. `Object`

`Object.keys()`, `values()`, `entries()`, `fromEntries()`, `assign()`, `create()`,
`freeze()`, `isFrozen()`, `seal()`, `isSealed()`, `preventExtensions()`,
`isExtensible()`, `getPrototypeOf()`, `setPrototypeOf()`, `getOwnPropertyNames()`,
`getOwnPropertySymbols()`, `getOwnPropertyDescriptor()`, `getOwnPropertyDescriptors()`,
`defineProperty()`, `defineProperties()`, `hasOwn()`, `is()`, `groupBy()`.

Instance: `hasOwnProperty()` (prefer `Object.hasOwn`), `isPrototypeOf()`,
`propertyIsEnumerable()`, `toString()`, `valueOf()`, `toLocaleString()`.

## 5. `Array`

**Static:** `Array.from()`, `Array.of()`, `Array.isArray()`.
**Instance (non-mutating):** `at()`, `concat()`, `entries()`, `every()`, `filter()`,
`find()`, `findIndex()`, `findLast()`, `findLastIndex()`, `flat()`, `flatMap()`,
`forEach()`, `includes()`, `indexOf()`, `join()`, `keys()`, `lastIndexOf()`, `map()`,
`reduce()`, `reduceRight()`, `slice()`, `some()`, `toLocaleString()`, `toReversed()`,
`toSorted()`, `toSpliced()`, `toString()`, `values()`, `with()`.
**Mutating:** `copyWithin()`, `fill()`, `pop()`, `push()`, `reverse()`, `shift()`,
`sort()`, `splice()`, `unshift()`.
**Properties:** `length`.

```js
// Classic patterns
const total = nums.reduce((sum, n) => sum + n, 0);
const names = users.map(u => u.name).filter(Boolean).sort();
const found = items.find(x => x.id === 42);
```

## 6. `String`

`at()`, `charAt()`, `charCodeAt()`, `codePointAt()`, `concat()`, `endsWith()`,
`includes()`, `indexOf()`, `lastIndexOf()`, `localeCompare()`, `match()`, `matchAll()`,
`normalize()`, `padEnd()`, `padStart()`, `repeat()`, `replace()`, `replaceAll()`,
`search()`, `slice()`, `split()`, `startsWith()`, `substring()`, `toLowerCase()`,
`toUpperCase()`, `toLocaleLowerCase()`, `toLocaleUpperCase()`, `trim()`, `trimStart()`,
`trimEnd()`, `toString()`, `valueOf()`, `isWellFormed()`, `toWellFormed()`.
`String.raw` for raw template strings.

Template literals: `` `Hello ${name}` `` with `.tag` and `` String.raw`...` ``.

## 7. `Number`, `Math`, `BigInt`

**Number static:** `isFinite()`, `isInteger()`, `isNaN()`, `isSafeInteger()`,
`parseFloat()`, `parseInt()`.
**Number instance:** `toExponential()`, `toFixed()`, `toLocaleString()`, `toPrecision()`,
`toString(radix)`.
**Constants:** `EPSILON`, `MAX_SAFE_INTEGER`, `MIN_SAFE_INTEGER`, `MAX_VALUE`,
`MIN_VALUE`, `NaN`, `POSITIVE_INFINITY`, `NEGATIVE_INFINITY`.
Formatting: `Intl.NumberFormat`.

**Math:** `abs`, `acos`, `acosh`, `asin`, `asinh`, `atan`, `atan2`, `atanh`, `cbrt`,
`ceil`, `clz32`, `cos`, `cosh`, `exp`, `expm1`, `floor`, `fround`, `hypot`, `imul`,
`log`, `log10`, `log1p`, `log2`, `max`, `min`, `pow`, `random`, `round`, `sign`,
`sin`, `sinh`, `sqrt`, `tan`, `tanh`, `trunc`.
Constants: `Math.E`, `LN10`, `LN2`, `LOG10E`, `LOG2E`, `PI`, `SQRT1_2`, `SQRT2`.

**BigInt:** `BigInt(n)`, `123n`, `BigInt.asIntN()`, `asUintN()`.

## 8. `JSON`

| Method | What it does |
|---|---|
| `JSON.parse(text, reviver)` | String → object. |
| `JSON.stringify(value, replacer, space)` | Object → string (cycle error). |
| `JSON.rawJSON()`, `JSON.isRawJSON()` | Raw numeric literal preservation (ES2025+). |

## 9. `Date`

**Static:** `Date.now()`, `Date.parse()`, `Date.UTC()`.
**Getters:** `getFullYear`, `getMonth` (0-based), `getDate`, `getDay`, `getHours`,
`getMinutes`, `getSeconds`, `getMilliseconds`, `getTime`, `getTimezoneOffset`,
`getUTCFullYear`, `getUTCMonth`, `getUTCDate`, `getUTCDay`, `getUTCHours`, …
**Setters:** `setFullYear`, `setMonth`, `setDate`, `setHours`, `setMinutes`,
`setSeconds`, `setMilliseconds`, `setTime`, `setUTC*`.
**Output:** `toISOString`, `toJSON`, `toDateString`, `toTimeString`,
`toLocaleDateString`, `toLocaleTimeString`, `toLocaleString`, `toString`, `valueOf`,
`toUTCString`.

> For serious date work use `Intl.DateTimeFormat` or **Temporal** (`Temporal.PlainDate`,
> `Temporal.ZonedDateTime`, `Temporal.Duration`, `Temporal.Now`).

## 10. `RegExp`

**Methods:** `exec()`, `test()`, `toString()`.
**Flags:** `g` (global), `i` (ignore case), `m` (multiline), `s` (dotAll), `u` (unicode),
`v` (unicode sets), `y` (sticky), `d` (indices).
**String-side:** `match`, `matchAll`, `replace`, `replaceAll`, `search`, `split`.
Named groups `(?<name>...)` → `result.groups.name`.

## 11. Collections

| Type | Key methods |
|---|---|
| `Map` | `set`, `get`, `has`, `delete`, `clear`, `forEach`, `keys`, `values`, `entries`, `size` |
| `Set` | `add`, `has`, `delete`, `clear`, `forEach`, `keys`, `values`, `entries`, `size` |
| `WeakMap` / `WeakSet` | Same core API, keys must be objects, not enumerable |
| `WeakRef` / `FinalizationRegistry` | Weak references & cleanup callbacks |

## 12. `Promise` & Async

| API | What it does |
|---|---|
| `new Promise((resolve, reject) => {})` | Create a promise. |
| `.then(onFulfilled, onRejected)` | Chain success/failure. |
| `.catch(onRejected)` | Handle rejection. |
| `.finally(onFinally)` | Always run. |
| `Promise.resolve(v)` / `reject(err)` | Wrap value / rejection. |
| `Promise.all(iterable)` | Wait for all, fail fast. |
| `Promise.allSettled(iterable)` | Wait for all, never rejects. |
| `Promise.race(iterable)` | First settled wins. |
| `Promise.any(iterable)` | First fulfilled wins (`AggregateError` if all fail). |
| `Promise.withResolvers()` | `{ promise, resolve, reject }`. |
| `Promise.try(fn)` | Promise-wrapped synchronous call. |

## 13. Iterators, Generators, Symbols

- `Symbol.iterator`, `Symbol.asyncIterator`, `Symbol.toStringTag`, `Symbol.toPrimitive`,
  `Symbol.hasInstance`, `Symbol.species`, `Symbol.isConcatSpreadable`,
  `Symbol.unscopables`; `Symbol.for()`, `Symbol.keyFor()`.
- Generator objects: `next(value)`, `return(value)`, `throw(err)`.
- `for...of`, `for await...of`, spread, destructuring all use iteration.
- `Array.from(iterable)`, `Array.fromAsync(iterable)`.

## 14. `Proxy` & `Reflect`

**Proxy traps:** `get`, `set`, `has`, `deleteProperty`, `ownKeys`, `apply`, `construct`,
`defineProperty`, `getOwnPropertyDescriptor`, `getPrototypeOf`, `setPrototypeOf`,
`isExtensible`, `preventExtensions`.

**Reflect:** `get`, `set`, `has`, `deleteProperty`, `ownKeys`, `apply`, `construct`,
`defineProperty`, `getOwnPropertyDescriptor`, `getPrototypeOf`, `setPrototypeOf`,
`isExtensible`, `preventExtensions`.

## 15. Classes

```js
class Animal {
  static count = 0;              // static field
  #secret = 42;                  // private field
  static { Animal.count++; }     // static block
  constructor(name) { this.name = name; }
  get label() { return this.name; }
  speak() { return `${this.name} speaks`; }
}
class Dog extends Animal {
  speak() { return `${super.speak()} — woof`; }
}
```
Keywords: `extends`, `super`, `static`, `get`/`set`, `#private`, `new.target`, `class expressions`.

## 16. Errors

Base: `Error`. Subclasses: `TypeError`, `RangeError`, `ReferenceError`,
`SyntaxError`, `URIError`, `EvalError`, `AggregateError`, `SuppressedError`.
Properties: `message`, `name`, `stack`, `cause`. Custom errors extend `Error`.

## 17. `Intl`

`Intl.Collator`, `Intl.DateTimeFormat`, `Intl.DisplayNames`, `Intl.DurationFormat`,
`Intl.ListFormat`, `Intl.Locale`, `Intl.NumberFormat`, `Intl.PluralRules`,
`Intl.RelativeTimeFormat`, `Intl.Segmenter`, `Intl.supportedValuesOf()`.

## 18. DOM API

### Selecting
`document.getElementById()`, `querySelector()`, `querySelectorAll()`,
`getElementsByClassName()`, `getElementsByTagName()`, `getElementsByName()`,
`element.closest()`, `element.matches()`.

### Creating & inserting
`document.createElement()`, `createTextNode()`, `createComment()`,
`createDocumentFragment()`, `createRange()`;
`append()`, `prepend()`, `before()`, `after()`, `replaceWith()`, `remove()`,
`replaceChildren()`, `insertAdjacentElement()`, `insertAdjacentHTML()`,
`insertAdjacentText()`, `cloneNode()`, `adoptNode()`.

### Reading & writing content
`textContent`, `innerText`, `innerHTML`, `outerHTML`, `dataset`, `value`,
`getAttribute()`, `setAttribute()`, `hasAttribute()`, `removeAttribute()`,
`toggleAttribute()`, `attributes`, `id`, `className`, `classList`
(`add`, `remove`, `toggle`, `replace`, `contains`, `length`), `style`
(`setProperty`, `getPropertyValue`, `removeProperty`, `cssText`), `hidden`, `title`.

### Traversal
`parentNode`, `parentElement`, `children`, `childNodes`, `firstChild`, `lastChild`,
`firstElementChild`, `lastElementChild`, `nextSibling`, `previousSibling`,
`nextElementSibling`, `previousElementSibling`.

### Measurement & scrolling
`getBoundingClientRect()`, `getClientRects()`, `offsetWidth/Height`, `offsetTop/Left`,
`clientWidth/Height`, `scrollWidth/Height`, `scrollTop/Left`, `scrollIntoView()`,
`scrollTo()`, `scrollBy()`, `getComputedStyle()`.

### Forms
`form.elements`, `form.submit()`, `form.reset()`, `form.checkValidity()`,
`form.reportValidity()`, `input.value`, `input.checked`, `select.selectedIndex`,
`select.selectedOptions`, `input.files`, `input.validity`, `setCustomValidity()`,
`input.select()`, `input.setSelectionRange()`.

### Events
`addEventListener(type, handler, options)`, `removeEventListener()`,
`dispatchEvent()`, `CustomEvent`, `EventTarget`, `AbortSignal` (for removal).
Common types: `click`, `dblclick`, `mousedown/up/move/enter/leave/over/out`,
`contextmenu`, `wheel`, `keydown/up/press`, `input`, `change`, `submit`, `reset`,
`focus/blur/focusin/focusout`, `DOMContentLoaded`, `load`, `beforeunload`,
`resize`, `scroll`, `pointerdown/move/up/cancel`, `touchstart/move/end`,
`drag/dragstart/dragend/dragenter/dragleave/dragover/drop`,
`copy/cut/paste`, `play/pause/ended/timeupdate/loadedmetadata`,
`animationstart/end`, `transitionstart/end/run`, `error`, `online/offline`,
`hashchange`, `popstate`, `message`, `storage`, `visibilitychange`.

## 19. Browser / Web APIs

| Area | Key APIs |
|---|---|
| Storage | `localStorage`, `sessionStorage`, `indexedDB`, `caches`, `document.cookie` |
| Network | `fetch`, `Request`, `Response`, `Headers`, `AbortController`, `XMLHttpRequest`, `WebSocket`, `EventSource`, `navigator.sendBeacon` |
| URLs | `URL`, `URLSearchParams` |
| Data | `FormData`, `Blob`, `File`, `FileReader`, `FileList`, `DataTransfer` |
| Encoding | `TextEncoder`, `TextDecoder`, `CompressionStream`, `DecompressionStream` |
| Observers | `MutationObserver`, `IntersectionObserver`, `ResizeObserver`, `PerformanceObserver` |
| Animation | `Element.animate()`, `KeyframeEffect`, `Animation`, `document.timeline` |
| Workers | `Worker`, `SharedWorker`, `ServiceWorker`, `MessageChannel`, `BroadcastChannel` |
| Media | `navigator.mediaDevices.getUserMedia()`, `MediaRecorder`, `HTMLMediaElement` |
| Graphics | `canvas.getContext('2d'\|'webgl2'\|'webgpu')`, `OffscreenCanvas` |
| Device | `navigator.geolocation`, `navigator.clipboard`, `navigator.vibrate`, `navigator.share`, `navigator.permissions`, `navigator.connection` |
| History/Nav | `history.pushState/replaceState/back/forward`, `location`, `navigator` |
| Performance | `performance.now()`, `performance.mark()`, `performance.measure()`, `PerformanceObserver` |
| Crypto | `crypto.getRandomValues()`, `crypto.subtle.digest/encrypt/decrypt/sign/verify/generateKey` |
| Fullscreen/PiP | `requestFullscreen()`, `requestPictureInPicture()` |
| Drag & Drop | `draggable`, `DataTransfer`, drag events |

## 20. Modules

```js
export default fn;            // default export
export { a, b as c };         // named exports
export const x = 1;
import def from './m.js';
import { a, c } from './m.js';
import * as ns from './m.js';
const mod = await import('./m.js');  // dynamic
import.meta.url;                     // module URL
```

## 21. Strict Mode & Key Gotchas

- `"use strict";` — no undeclared vars, no duplicate params, `this` is `undefined` in plain calls.
- `NaN !== NaN` — use `Number.isNaN`.
- `typeof null === "object"` — check `x === null`.
- `==` coerces — prefer `===`.
- Array `sort()` is lexicographic by default and mutates.
- `for...in` walks inherited keys — use `for...of`/`Object.keys`.
- Floating point: `0.1 + 0.2 !== 0.3`.
