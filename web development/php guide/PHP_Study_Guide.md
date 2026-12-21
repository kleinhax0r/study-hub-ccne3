# PHP Study Guide

**A Sophisticated Reference to Core PHP Commands, Functions, and Concepts**

*Prepared as a structured study companion — covering syntax, built-in functions, usage patterns, and practical explanations.*

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [PHP Language Basics & Syntax Commands](#2-php-language-basics--syntax-commands)
3. [Superglobals & Magic Constants](#3-superglobals--magic-constants)
4. [Output, Variables, Types & Debugging](#4-output-variables-types--debugging)
5. [String Functions](#5-string-functions)
6. [Array Functions](#6-array-functions)
7. [Math Functions](#7-math-functions)
8. [Control Structures & Functions](#8-control-structures--functions)
9. [File System & I/O](#9-file-system--io)
10. [Date & Time](#10-date--time)
11. [JSON & Serialization](#11-json--serialization)
12. [Regular Expressions (PCRE)](#12-regular-expressions-pcre)
13. [HTTP, Forms, Headers & Input Validation](#13-http-forms-headers--input-validation)
14. [Sessions & Cookies](#14-sessions--cookies)
15. [Database — MySQLi](#15-database--mysqli)
16. [Database — PDO](#16-database--pdo)
17. [Object-Oriented PHP & Reflection](#17-object-oriented-php--reflection)
18. [Error Handling, Configuration & Environment](#18-error-handling-configuration--environment)
19. [Network, cURL & Mail](#19-network-curl--mail)
20. [Images, Output Buffering & Compression](#20-images-output-buffering--compression)
21. [Security Essentials](#21-security-essentials)
22. [PHP CLI Commands](#22-php-cli-commands)
23. [Quick Reference Appendix](#23-quick-reference-appendix)

---

## 1. Introduction

PHP (Hypertext Preprocessor) is a server-side scripting language designed primarily for web development. It can be embedded in HTML, executed via a web server, or run from the command line.

### How PHP Runs

| Mode | Description | Typical Use |
|------|-------------|-------------|
| **Web server module/CGI** | PHP processes `.php` files requested through Apache/Nginx/PHP-FPM. | Websites, APIs |
| **CLI** | PHP runs scripts directly from the terminal. | Cron jobs, scripts, tooling |
| **Built-in server** | `php -S localhost:8000` starts a development server. | Local development |

### Basic PHP File

```php
<?php
// PHP code goes here
echo "Hello, World!";
?>
```

> **Note:** The closing `?>` tag is optional in pure-PHP files and often omitted to prevent accidental whitespace output.

---

## 2. PHP Language Basics & Syntax Commands

These are language constructs and statements — the fundamental "commands" of PHP syntax.

| Command / Construct | Syntax / Example | Use | Explanation |
|---------------------|------------------|-----|-------------|
| `<?php ... ?>` | `<?php echo "Hi"; ?>` | PHP delimiter | Marks the beginning and end of PHP code. Everything outside is treated as raw output (usually HTML). |
| `echo` | `echo "Hello", " World";` | Output | Outputs one or more strings. Faster than `print`; has no return value. Can take multiple arguments. |
| `print` | `print "Hello";` | Output | Outputs a string and returns `1`. Useful in expressions where a return value matters. |
| `printf` | `printf("Price: %.2f", 19.99);` | Formatted output | Outputs a formatted string using placeholders (`%s`, `%d`, `%f`, etc.). |
| `sprintf` | `$s = sprintf("%02d", 5);` | Format to string | Returns a formatted string instead of printing it. Ideal for building strings. |
| `var_dump` | `var_dump($arr);` | Debug output | Displays structured information about a variable: type, length, and value. Essential for debugging. |
| `print_r` | `print_r($arr);` | Readable debug | Prints human-readable information about a variable, especially arrays/objects. |
| `$variable` | `$name = "Ada";` | Variable declaration | Variables start with `$`. PHP is loosely typed; type is determined by the assigned value. |
| `const` | `const PI = 3.14159;` | Constant | Defines a compile-time constant inside classes or at top level. Cannot be changed. |
| `define` | `define("APP_NAME", "MyApp");` | Runtime constant | Defines a constant at runtime. Useful for conditional or dynamic constant names. |
| `//`, `#`, `/* */` | `// comment` | Comments | Single-line (`//`, `#`) and multi-line (`/* ... */`) comments. Ignored by PHP. |
| `.` | `$full = $first . " " . $last;` | String concatenation | Joins two strings together. |
| `.=` | `$msg .= " more";` | Append concatenation | Appends a string to an existing variable. |
| `=` | `$x = 5;` | Assignment | Assigns a value to a variable. |
| `==` / `===` | `$a == $b` / `$a === $b` | Comparison | `==` compares value with type juggling; `===` compares value and type (strict). Prefer `===`. |
| `!=` / `!==` | `$a !== $b` | Inequality | Not equal; `!==` checks type too. |
| `<=>` | `$a <=> $b` | Spaceship operator | Returns -1, 0, or 1. Useful for sorting callbacks. |
| `??` | `$name = $_GET['name'] ?? 'Guest';` | Null coalescing | Returns the left operand if it exists and is not null; otherwise returns the right operand. |
| `??=` | `$count ??= 0;` | Null coalescing assignment | Assigns the right value only if the variable is null or undefined. |
| `?:` | `$name = $input ?: 'default';` | Ternary short | Returns left if truthy, otherwise right. |
| `? :` | `$x = $cond ? 'yes' : 'no';` | Ternary | Compact if/else expression. |
| `if / elseif / else` | `if ($x > 0) { ... }` | Conditional | Executes code blocks based on conditions. |
| `switch` | `switch ($role) { case 'admin': ... }` | Multi-branch conditional | Compares one value against many cases. Use `break` to prevent fall-through. |
| `match` | `$result = match($code) { 200 => 'OK' };` | Strict match expression | PHP 8+. Like switch but uses strict comparison, returns a value, and has no fall-through. |
| `for` | `for ($i=0; $i<10; $i++)` | Loop | Repeats code a known number of times. |
| `foreach` | `foreach ($arr as $k => $v)` | Loop over iterable | Iterates over arrays and objects. Most common loop for collections. |
| `while` | `while ($row = fetch())` | Loop | Repeats while condition is true; condition checked before each iteration. |
| `do...while` | `do { ... } while ($cond);` | Loop | Executes at least once; condition checked after iteration. |
| `break` | `break;` / `break 2;` | Exit loop/switch | Exits the current loop or switch. Optional numeric argument exits nested structures. |
| `continue` | `continue;` | Skip iteration | Skips to the next loop iteration. |
| `return` | `return $value;` | Return from function | Exits a function and optionally sends a value back to the caller. |
| `include` / `require` | `require 'config.php';` | File inclusion | Inserts and executes another PHP file. `require` fatals on failure; `include` warns. |
| `include_once` / `require_once` | `require_once 'db.php';` | Safe inclusion | Same as include/require but prevents duplicate inclusion. Preferred for config/class files. |
| `fn()` | `$double = fn($n) => $n * 2;` | Arrow function | Short closure syntax (PHP 7.4+). Single expression, auto-captures outer variables by value. |
| `function` | `function add($a, $b) { return $a+$b; }` | Function declaration | Defines a reusable block of code. |
| `global` | `global $db;` | Scope access | Imports a global variable into function scope. Use sparingly; prefer dependency injection. |
| `static` | `static $count = 0;` | Static variable | Preserves a local variable's value between function calls. |
| `try / catch / finally` | `try { ... } catch (Exception $e) { ... }` | Exception handling | Handles runtime errors gracefully. `finally` runs regardless of exception outcome. |
| `throw` | `throw new Exception("Error");` | Throw exception | Signals an error condition. Can also be used as an expression in PHP 8+. |
| `declare` | `declare(strict_types=1);` | Directive | Sets execution directives. `strict_types=1` enforces strict type checking for function calls. |

---

## 3. Superglobals & Magic Constants

### Superglobals

Superglobals are built-in arrays available in all scopes — no `global` keyword needed.

| Superglobal | Use | Explanation | Example |
|-------------|-----|-------------|---------|
| `$_GET` | URL query parameters | Contains key-value pairs from the URL query string. | `$_GET['id']` from `?id=5` |
| `$_POST` | Form POST data | Contains data sent via HTTP POST (typically forms). | `$_POST['email']` |
| `$_REQUEST` | GET + POST + COOKIE | Combined input array. Convenient but less explicit; prefer `$_GET`/`$_POST`. | `$_REQUEST['q']` |
| `$_FILES` | Uploaded files | Contains metadata for uploaded files: name, type, tmp_name, error, size. | `$_FILES['avatar']['tmp_name']` |
| `$_COOKIE` | Browser cookies | Contains cookies sent by the client. | `$_COOKIE['theme']` |
| `$_SESSION` | Session data | Stores data across requests for a user session. Requires `session_start()`. | `$_SESSION['user_id']` |
| `$_SERVER` | Server/request info | Headers, paths, script locations, request method, IP, etc. | `$_SERVER['REQUEST_METHOD']` |
| `$_ENV` | Environment variables | Environment variables passed to PHP. | `$_ENV['APP_ENV']` |
| `$GLOBALS` | All global variables | Associative array of every variable in global scope. | `$GLOBALS['config']` |

### Magic Constants

Magic constants change depending on where they are used; they are resolved at compile time.

| Constant | Use | Explanation |
|----------|-----|-------------|
| `__LINE__` | Current line number | Useful for debugging/logging. |
| `__FILE__` | Full file path | Absolute path of the current file. |
| `__DIR__` | Directory of file | Directory of the current file; preferred over `dirname(__FILE__)`. |
| `__FUNCTION__` | Function name | Name of the current function. |
| `__CLASS__` | Class name | Name of the current class, including namespace. |
| `__METHOD__` | Class method name | Class name + method name. |
| `__NAMESPACE__` | Current namespace | Name of the current namespace. |
| `__TRAIT__` | Trait name | Name of the current trait. |

---

## 4. Output, Variables, Types & Debugging

| Function / Command | Syntax | Use | Explanation |
|--------------------|--------|-----|-------------|
| `echo` | `echo $value;` | Output text/HTML | Language construct for sending output. Supports multiple arguments. |
| `print` | `print($value);` | Output text | Like echo, but returns 1 and accepts only one argument. |
| `var_dump()` | `var_dump($var);` | Detailed debug | Shows type, size, and value recursively. Best for development debugging. |
| `print_r()` | `print_r($arr, true);` | Readable dump | Human-readable representation. Pass `true` to return as string instead of printing. |
| `var_export()` | `var_export($arr, true);` | Parsable output | Returns/outputs a parseable PHP representation of a variable. Useful for config/cache generation. |
| `gettype()` | `gettype($x);` | Get type name | Returns the type as a string: `integer`, `string`, `array`, etc. |
| `get_debug_type()` | `get_debug_type($x);` | Clean type name | PHP 8+. Returns a clearer type name, especially useful for objects and native types. |
| `settype()` | `settype($x, "int");` | Convert type in place | Changes the variable's type directly. |
| `intval()` | `intval("42");` | Cast to integer | Converts a value to integer. |
| `floatval()` | `floatval("3.14");` | Cast to float | Converts a value to float. |
| `strval()` | `strval(100);` | Cast to string | Converts a value to string. |
| `boolval()` | `boolval(1);` | Cast to boolean | Converts a value to boolean. |
| `isset()` | `isset($x, $y);` | Check existence | Returns `true` if variable exists and is not null. Can check multiple variables. |
| `empty()` | `empty($x);` | Check empty-ish | Returns `true` for `""`, `0`, `"0"`, `null`, `false`, `[]`. |
| `unset()` | `unset($x);` | Destroy variable | Removes a variable or array element. |
| `is_null()` | `is_null($x);` | Type check | True if value is null. |
| `is_string()` | `is_string($x);` | Type check | True if value is a string. |
| `is_int()` / `is_integer()` | `is_int($x);` | Type check | True if value is an integer. |
| `is_float()` | `is_float($x);` | Type check | True if value is a float/double. |
| `is_bool()` | `is_bool($x);` | Type check | True if value is boolean. |
| `is_array()` | `is_array($x);` | Type check | True if value is an array. |
| `is_object()` | `is_object($x);` | Type check | True if value is an object. |
| `is_numeric()` | `is_numeric("12.5");` | Numeric check | True if value is a number or numeric string. |
| `is_callable()` | `is_callable($fn);` | Callable check | True if value can be called as a function. |
| `is_iterable()` | `is_iterable($x);` | Iterable check | True if value is array or Traversable. |
| `serialize()` | `serialize($obj);` | Serialize value | Converts a value into a storable string representation. |
| `unserialize()` | `unserialize($str);` | Restore value | Recreates a PHP value from serialized string. **Never unserialize untrusted input.** |

---
## 5. String Functions

Strings are one of the most commonly manipulated data types in web development.

### Case & Formatting

| Function | Syntax | Use | Explanation |
|----------|--------|-----|-------------|
| `strtolower()` | `strtolower("HELLO")` | Lowercase | Converts all characters to lowercase. |
| `strtoupper()` | `strtoupper("hello")` | Uppercase | Converts all characters to uppercase. |
| `ucfirst()` | `ucfirst("hello")` | Capitalize first | Uppercases the first character of a string. |
| `ucwords()` | `ucwords("hello world")` | Title case words | Uppercases the first character of each word. |
| `lcfirst()` | `lcfirst("Hello")` | Lowercase first | Lowercases the first character. |
| `trim()` | `trim("  hi  ")` | Trim whitespace | Removes whitespace (or specified chars) from both ends. |
| `ltrim()` / `rtrim()` | `ltrim($s)` | Left/right trim | Removes whitespace from the left or right side only. |
| `str_pad()` | `str_pad("7", 3, "0", STR_PAD_LEFT)` | Pad string | Pads a string to a certain length with another string. Useful for IDs, formatting. |
| `str_repeat()` | `str_repeat("-", 10)` | Repeat string | Repeats a string N times. |
| `nl2br()` | `nl2br($text)` | Newlines to `<br>` | Converts newline characters to HTML `<br>` tags. Useful for displaying user text in HTML. |
| `number_format()` | `number_format(1234.5, 2)` | Format number | Formats a number with grouped thousands and decimal places. |
| `printf()` / `sprintf()` | `sprintf("%.2f", 3.1)` | Format string | Builds formatted strings with placeholders (`%s` string, `%d` int, `%f` float). |
| `wordwrap()` | `wordwrap($text, 75)` | Wrap text | Wraps a string to a given number of characters. |

### Search, Test & Extract

| Function | Syntax | Use | Explanation |
|----------|--------|-----|-------------|
| `strlen()` | `strlen("hello")` | String length | Returns the number of bytes in a string. Use `mb_strlen()` for multibyte/UTF-8. |
| `strpos()` | `strpos($s, "world")` | Find position | Returns position of first occurrence, or `false` if not found. Use strict comparison (`!== false`). |
| `strrpos()` | `strrpos($s, "/")` | Find last position | Returns position of the last occurrence. |
| `str_contains()` | `str_contains($s, "php")` | Contains check | PHP 8+. Returns `true` if substring exists. Cleaner than `strpos() !== false`. |
| `str_starts_with()` | `str_starts_with($s, "http")` | Prefix check | PHP 8+. Checks whether string starts with given substring. |
| `str_ends_with()` | `str_ends_with($file, ".php")` | Suffix check | PHP 8+. Checks whether string ends with given substring. |
| `substr()` | `substr($s, 0, 5)` | Extract substring | Returns part of a string by offset and optional length. |
| `str_replace()` | `str_replace("old", "new", $s)` | Replace text | Replaces all occurrences of search with replacement. Also works on arrays. |
| `str_ireplace()` | `str_ireplace("php", "PHP", $s)` | Case-insensitive replace | Same as `str_replace` but case-insensitive. |
| `substr_replace()` | `substr_replace($s, "X", 0, 1)` | Replace by position | Replaces part of a string at a specific position/length. |
| `str_split()` | `str_split("abc")` | Split to chars | Converts a string into an array of characters/chunks. |
| `explode()` | `explode(",", $csv)` | Split by delimiter | Splits a string into an array by a delimiter. |
| `implode()` / `join()` | `implode(", ", $arr)` | Join array | Joins array elements into a string with a glue string. |
| `strrev()` | `strrev("abc")` | Reverse string | Returns the string reversed. |
| `strcmp()` | `strcmp($a, $b)` | Compare strings | Binary-safe string comparison. Returns <0, 0, or >0. |
| `strcasecmp()` | `strcasecmp($a, $b)` | Case-insensitive compare | Same as `strcmp` but case-insensitive. |
| `substr_count()` | `substr_count($s, "a")` | Count occurrences | Counts how many times a substring appears. |

### HTML, URL & Encoding

| Function | Syntax | Use | Explanation |
|----------|--------|-----|-------------|
| `htmlspecialchars()` | `htmlspecialchars($input, ENT_QUOTES, 'UTF-8')` | Escape HTML | Converts special characters (`<`, `>`, `&`, `"`, `'`) to HTML entities. **Essential for XSS prevention.** |
| `htmlentities()` | `htmlentities($s)` | Encode all entities | Converts all applicable characters to HTML entities. More aggressive than `htmlspecialchars`. |
| `html_entity_decode()` | `html_entity_decode($s)` | Decode entities | Converts HTML entities back to characters. |
| `strip_tags()` | `strip_tags($html)` | Remove HTML tags | Strips HTML/PHP tags from a string. Useful for sanitizing, but not a full XSS defense. |
| `addslashes()` | `addslashes($s)` | Escape quotes | Adds backslashes before quotes. **Not sufficient for SQL security** — use prepared statements. |
| `urlencode()` | `urlencode($param)` | Encode URL component | Encodes a string for use in a URL query parameter (spaces become `+`). |
| `rawurlencode()` | `rawurlencode($path)` | Encode URL path | Encodes per RFC 3986 (spaces become `%20`). Better for path segments. |
| `urldecode()` / `rawurldecode()` | `urldecode($s)` | Decode URL | Decodes URL-encoded strings. |
| `http_build_query()` | `http_build_query(['a'=>1])` | Build query string | Converts an array into a URL-encoded query string. |
| `parse_url()` | `parse_url($url)` | Parse URL | Breaks a URL into components: scheme, host, path, query, fragment, etc. |
| `parse_str()` | `parse_str($query, $out)` | Parse query string | Parses a query string into variables/array. |
| `base64_encode()` | `base64_encode($bin)` | Encode base64 | Encodes binary data as base64 text. Useful for transport, not encryption. |
| `base64_decode()` | `base64_decode($s)` | Decode base64 | Decodes base64-encoded data. |
| `md5()` / `sha1()` | `md5($s)` | Hash (legacy) | Generates hash digests. **Not for passwords** — use `password_hash()`. |
| `password_hash()` | `password_hash($pw, PASSWORD_DEFAULT)` | Hash password | Creates a secure password hash using bcrypt/argon2. |
| `password_verify()` | `password_verify($pw, $hash)` | Verify password | Verifies a password against a `password_hash()` output. |

### Multibyte / Encoding

| Function | Use | Explanation |
|----------|-----|-------------|
| `mb_strlen()` | UTF-8 length | Counts characters, not bytes. Use for international text. |
| `mb_substr()` | UTF-8 substring | Extracts substring by character count in multibyte strings. |
| `mb_strtolower()` / `mb_strtoupper()` | UTF-8 case | Case conversion safe for multibyte encodings. |
| `mb_convert_encoding()` | Convert encoding | Converts string between character encodings. |
| `iconv()` | Convert encoding | Another encoding conversion function; useful in many legacy contexts. |

---

## 6. Array Functions

Arrays in PHP are ordered maps — they can act as lists, dictionaries, sets, stacks, or trees.

### Creation & Inspection

| Function | Syntax | Use | Explanation |
|----------|--------|-----|-------------|
| `array()` / `[]` | `[1, 2, 3]` | Create array | Creates an array. `[]` is the modern short syntax. |
| `range()` | `range(1, 10)` | Generate sequence | Creates an array containing a range of elements. |
| `count()` | `count($arr)` | Count elements | Returns number of elements in an array/Countable. |
| `is_array()` | `is_array($x)` | Check array | Verifies a value is an array. |
| `array_key_exists()` | `array_key_exists('id', $arr)` | Key exists | Checks if a key exists, even if its value is null. |
| `in_array()` | `in_array('admin', $roles)` | Value exists | Checks if a value exists in an array. Use strict third arg when needed. |
| `array_search()` | `array_search('b', $arr)` | Find key by value | Returns the key for a value, or `false`. |
| `array_keys()` | `array_keys($arr)` | Get keys | Returns all keys, or keys matching a specific value. |
| `array_values()` | `array_values($arr)` | Reindex values | Returns all values as a numerically indexed array. |
| `array_is_list()` | `array_is_list($arr)` | List check | PHP 8.1+. True if array is a consecutive zero-indexed list. |
| `array_column()` | `array_column($users, 'email')` | Extract column | Pulls a single column from an array of arrays/objects. Extremely useful with DB rows. |

### Modification & Merging

| Function | Syntax | Use | Explanation |
|----------|--------|-----|-------------|
| `array_push()` | `array_push($arr, $v)` | Append | Adds elements to end. For one element, `$arr[] = $v` is preferred. |
| `array_pop()` | `array_pop($arr)` | Remove last | Removes and returns the last element. |
| `array_shift()` | `array_shift($arr)` | Remove first | Removes and returns the first element. Reindexes numeric keys. |
| `array_unshift()` | `array_unshift($arr, $v)` | Prepend | Adds elements to the beginning. |
| `array_merge()` | `array_merge($a, $b)` | Merge arrays | Merges arrays. String keys overwrite; numeric keys are reindexed/appended. |
| `array_merge_recursive()` | `array_merge_recursive($a, $b)` | Deep merge | Recursively merges arrays; duplicate string keys become arrays. |
| `array_replace()` | `array_replace($a, $b)` | Replace values | Replaces values in first array with values from later arrays by key. |
| `array_slice()` | `array_slice($arr, 1, 3)` | Extract portion | Returns a slice of the array without modifying original. |
| `array_splice()` | `array_splice($arr, 1, 2)` | Remove/replace portion | Removes/replaces a portion and can insert elements. Modifies original. |
| `array_combine()` | `array_combine($keys, $vals)` | Build map | Creates an array using one array for keys and another for values. |
| `array_fill()` | `array_fill(0, 5, "x")` | Fill array | Creates an array filled with a value. |
| `array_flip()` | `array_flip($arr)` | Swap keys/values | Exchanges keys and values. |
| `array_unique()` | `array_unique($arr)` | Remove duplicates | Removes duplicate values. |
| `array_reverse()` | `array_reverse($arr)` | Reverse order | Returns array in reverse order. |
| `compact()` | `compact('name','age')` | Variables to array | Creates array from variable names and their values. |
| `extract()` | `extract($arr)` | Array to variables | Imports array keys as variables. **Use cautiously**; can overwrite variables. |

### Sorting

| Function | Use | Explanation |
|----------|-----|-------------|
| `sort()` / `rsort()` | Sort by value | Sorts ascending/descending; reindexes keys. |
| `asort()` / `arsort()` | Sort by value, keep keys | Sorts values while preserving key associations. |
| `ksort()` / `krsort()` | Sort by key | Sorts by keys ascending/descending. |
| `usort()` | Custom value sort | Sorts using a user-defined comparison callback. |
| `uasort()` / `uksort()` | Custom sort, keep keys | User-defined sort by value/key while preserving associations. |
| `natsort()` | Natural sort | Sorts strings in human/natural order (`item2` before `item10`). |
| `array_multisort()` | Multi-array sort | Sorts multiple arrays or multidimensional arrays. |
| `shuffle()` | Randomize | Randomly shuffles array elements. |

### Functional / Iteration

| Function | Syntax | Use | Explanation |
|----------|--------|-----|-------------|
| `array_map()` | `array_map(fn($n)=>$n*2, $arr)` | Transform | Applies a callback to each element and returns a new array. |
| `array_filter()` | `array_filter($arr, fn($n)=>$n>0)` | Filter | Keeps elements where callback returns truthy. |
| `array_reduce()` | `array_reduce($arr, fn($c,$n)=>$c+$n, 0)` | Reduce to value | Iteratively reduces array to a single value (sum, build string, etc.). |
| `array_walk()` | `array_walk($arr, $callback)` | Apply in place | Applies callback to each element; useful for side effects or modifying by reference. |
| `foreach` | `foreach ($arr as $k => $v)` | Iterate | The standard, readable way to loop through arrays. |

### Set/Comparison Operations

| Function | Use | Explanation |
|----------|-----|-------------|
| `array_diff()` | Difference | Values in first array not present in others. |
| `array_intersect()` | Intersection | Values present in all arrays. |
| `array_diff_key()` / `array_intersect_key()` | Key-based comparison | Compare arrays by keys instead of values. |
| `array_sum()` / `array_product()` | Aggregate | Calculates sum or product of values. |

---

## 7. Math Functions

| Function | Syntax | Use | Explanation |
|----------|--------|-----|-------------|
| `abs()` | `abs(-5)` | Absolute value | Returns non-negative magnitude. |
| `ceil()` | `ceil(4.2)` | Round up | Rounds up to nearest integer. |
| `floor()` | `floor(4.8)` | Round down | Rounds down to nearest integer. |
| `round()` | `round(3.456, 2)` | Round | Rounds to nearest integer or specified decimal precision. |
| `intdiv()` | `intdiv(7, 2)` | Integer division | Returns integer quotient, discarding remainder. |
| `max()` / `min()` | `max(1, 5, 3)` | Extremes | Returns largest/smallest value from arguments or array. |
| `pow()` | `pow(2, 8)` | Exponentiation | Raises number to a power. Can also use `**` operator. |
| `sqrt()` | `sqrt(16)` | Square root | Returns square root. |
| `rand()` / `mt_rand()` | `mt_rand(1, 100)` | Random int | Generates random integer. `mt_rand()` is generally faster/better. |
| `random_int()` | `random_int(1, 100)` | Cryptographic random | Cryptographically secure random integer. **Use for tokens, security, OTPs.** |
| `number_format()` | `number_format(1000, 2)` | Format number | Formats with thousands separator and decimals for display. |
| `is_nan()` / `is_finite()` / `is_infinite()` | `is_nan($v)` | Numeric validation | Checks special float states. |
| `base_convert()` | `base_convert("ff", 16, 10)` | Base conversion | Converts number between arbitrary bases. |
| `round()` with mode | `round(2.5, 0, PHP_ROUND_HALF_UP)` | Precise rounding | Supports rounding modes for financial/scientific needs. |

---

## 8. Control Structures & Functions

### Control Structures

| Construct | Example | Use | Explanation |
|-----------|---------|-----|-------------|
| `if` / `elseif` / `else` | `if ($age >= 18) { ... }` | Branching | Runs code based on boolean conditions. |
| `switch` | `switch ($status) { case 1: ...; break; }` | Multi-branch | Compares a value against fixed cases. Loose comparison; `break` required to avoid fall-through. |
| `match` | `match($x) { 1 => 'one', default => 'other' }` | Expression match | PHP 8+. Strict comparison, returns value, no fall-through. Throws `UnhandledMatchError` if no match and no default. |
| `for` | `for ($i=0; $i<5; $i++) {}` | Counted loop | Best when iteration count is known. |
| `foreach` | `foreach ($items as $item) {}` | Collection loop | Best for arrays/objects; can access key and value. |
| `while` | `while ($line = fgets($fh)) {}` | Conditional loop | Continues while condition is true. |
| `do...while` | `do { ... } while (!$ok);` | Post-test loop | Runs body at least once. |
| `break` / `continue` | `break 2;` | Loop control | `break` exits loop(s); `continue` skips to next iteration. |
| `return` | `return $result;` | Exit function | Returns control and optional value to caller. |
| `require` / `include` | `require_once __DIR__.'/config.php';` | Import code | Loads another file. `require` errors fatally if missing; `_once` prevents reloading. |

### Function-Related Commands

| Function/Construct | Syntax | Use | Explanation |
|--------------------|--------|-----|-------------|
| `function name()` | `function greet($name = "World") { return "Hi $name"; }` | Define function | Encapsulates reusable logic. Supports default args, type hints, return types. |
| Type declarations | `function add(int $a, int $b): int {}` | Type safety | Enforces parameter and return types. With `strict_types=1`, no implicit coercion. |
| Spread operator | `function sum(...$nums) {}` | Variadic args | Collects multiple arguments into an array; also spreads arrays into arguments. |
| `fn()` | `fn($x) => $x * 2` | Arrow function | Compact anonymous function; captures outer scope by value automatically. |
| Anonymous function | `$f = function($x) { return $x; };` | Closure | Function without a name; can `use ($var)` to capture outer variables. |
| `call_user_func()` | `call_user_func($fn, $arg)` | Dynamic call | Calls a callback with arguments. Useful when function name/callable is dynamic. |
| `call_user_func_array()` | `call_user_func_array($fn, $args)` | Dynamic call with array | Calls callback with arguments supplied as array. |
| `function_exists()` | `function_exists('str_contains')` | Check function | Tests if a function is defined. Useful for compatibility/polyfills. |
| `is_callable()` | `is_callable([$obj, 'method'])` | Check callable | Verifies that a variable can be invoked as a function/method. |
| `func_get_args()` | `func_get_args()` | Legacy variadics | Returns all arguments passed to a function. Prefer `...$args` in modern PHP. |

---

## 9. File System & I/O

| Function | Syntax | Use | Explanation |
|----------|--------|-----|-------------|
| `file_get_contents()` | `file_get_contents("data.txt")` | Read whole file | Reads entire file into a string. Also works with URLs/streams if enabled. |
| `file_put_contents()` | `file_put_contents("log.txt", $msg, FILE_APPEND)` | Write whole file | Writes data to a file. `FILE_APPEND` appends instead of overwriting. |
| `fopen()` | `fopen("file.txt", "r")` | Open file handle | Opens a file/stream and returns a handle. Modes: `r`, `w`, `a`, `r+`, `w+`, `a+`, `b`. |
| `fclose()` | `fclose($fh)` | Close handle | Closes an open file handle and releases resources. |
| `fread()` | `fread($fh, 1024)` | Read bytes | Reads up to N bytes from a handle. |
| `fwrite()` | `fwrite($fh, $data)` | Write bytes | Writes data to a file handle. |
| `fgets()` | `fgets($fh)` | Read line | Reads a single line from file. Common in line-by-line processing. |
| `fgetcsv()` | `fgetcsv($fh)` | Read CSV row | Parses a line from an open file as CSV fields. |
| `fputcsv()` | `fputcsv($fh, $row)` | Write CSV row | Formats an array as CSV and writes it to file. |
| `feof()` | `feof($fh)` | End-of-file check | Returns true when file pointer is at end of file. |
| `file_exists()` | `file_exists($path)` | Exists check | Checks whether a file or directory exists. |
| `is_file()` / `is_dir()` | `is_file($path)` | Type check | Determines whether path is a regular file or directory. |
| `is_readable()` / `is_writable()` | `is_writable($path)` | Permission check | Checks if file/directory can be read or written. |
| `filesize()` | `filesize($path)` | File size | Returns file size in bytes. |
| `filemtime()` | `filemtime($path)` | Modified time | Returns last modification timestamp. |
| `pathinfo()` | `pathinfo($path, PATHINFO_EXTENSION)` | Path parts | Returns dirname, basename, extension, filename. |
| `basename()` / `dirname()` | `basename($path)` | Path component | Extracts filename or directory portion from path. |
| `realpath()` | `realpath($path)` | Canonical path | Resolves `.`/`..` and symlinks to absolute path. Returns false if file doesn't exist. |
| `mkdir()` | `mkdir($dir, 0755, true)` | Create directory | Creates a directory. Third arg allows recursive creation. |
| `rmdir()` | `rmdir($dir)` | Remove directory | Removes an empty directory. |
| `unlink()` | `unlink($path)` | Delete file | Deletes a file. |
| `rename()` | `rename($old, $new)` | Move/rename | Renames or moves a file/directory. |
| `copy()` | `copy($src, $dst)` | Copy file | Copies a file. |
| `scandir()` | `scandir($dir)` | List directory | Returns array of files and directories in a path. |
| `glob()` | `glob("*.php")` | Pattern match files | Finds pathnames matching a pattern. |
| `move_uploaded_file()` | `move_uploaded_file($tmp, $dest)` | Save upload | Safely moves an uploaded file to a destination. Checks it was truly uploaded via HTTP POST. |
| `flock()` | `flock($fh, LOCK_EX)` | File locking | Advisory locking for concurrent file access. |
| `tempnam()` / `sys_get_temp_dir()` | `tempnam(sys_get_temp_dir(), 'pfx')` | Temp file | Creates/locates temporary files safely. |

---

## 10. Date & Time

| Function / Class | Syntax | Use | Explanation |
|------------------|--------|-----|-------------|
| `date()` | `date("Y-m-d H:i:s")` | Format timestamp | Formats a local date/time string from a Unix timestamp (defaults to now). |
| `time()` | `time()` | Current timestamp | Returns current Unix timestamp (seconds since epoch). |
| `strtotime()` | `strtotime("+1 week")` | Parse to timestamp | Parses an English textual datetime into a Unix timestamp. Powerful but validate input. |
| `mktime()` | `mktime(12, 0, 0, 12, 3, 2026)` | Build timestamp | Creates timestamp from hour, minute, second, month, day, year. |
| `microtime()` | `microtime(true)` | High-res time | Returns current time with microseconds; useful for profiling. |
| `date_default_timezone_set()` | `date_default_timezone_set('UTC')` | Set timezone | Sets default timezone for date functions. Should be set explicitly in apps. |
| `DateTime` | `new DateTime('now', new DateTimeZone('UTC'))` | Date object | Mutable date/time object with rich methods. |
| `DateTimeImmutable` | `new DateTimeImmutable('2026-01-01')` | Immutable date | Preferred for safety — operations return new objects instead of mutating. |
| `DateInterval` | `new DateInterval('P1D')` | Duration | Represents a time interval (e.g., 1 day, 2 hours). |
| `DatePeriod` | `new DatePeriod($start, $interval, $end)` | Date range | Iterates over recurring dates/times. |
| `date_diff()` / `diff()` | `$a->diff($b)` | Difference | Computes difference between two dates as `DateInterval`. |
| `date_create_from_format()` | `DateTime::createFromFormat('d/m/Y', '03/12/2026')` | Strict parse | Parses date from a specific format; safer than `strtotime` for known formats. |
| `format()` | `$dt->format(DateTime::ATOM)` | Format date object | Formats a DateTime object as string. |

**Common format characters:** `Y` 4-digit year, `m` month 01-12, `d` day 01-31, `H` 24-hour, `i` minutes, `s` seconds, `c` ISO 8601.

---

## 11. JSON & Serialization

| Function | Syntax | Use | Explanation |
|----------|--------|-----|-------------|
| `json_encode()` | `json_encode($data, JSON_PRETTY_PRINT)` | PHP to JSON | Converts PHP value to JSON string. Returns `false` on failure unless using throw flag. |
| `json_decode()` | `json_decode($json, true)` | JSON to PHP | Parses JSON. Second arg `true` returns associative arrays; `false`/omitted returns objects. |
| `json_validate()` | `json_validate($json)` | Validate JSON | PHP 8.3+. Checks if a string is valid JSON without decoding. |
| `json_last_error()` | `json_last_error()` | Last JSON error | Returns error code from last JSON operation. |
| `json_last_error_msg()` | `json_last_error_msg()` | Error message | Returns human-readable message for last JSON error. |
| `serialize()` | `serialize($data)` | PHP serialization | Converts PHP value to storable byte-stream string. PHP-specific format. |
| `unserialize()` | `unserialize($str, ['allowed_classes'=>false])` | PHP deserialization | Restores serialized value. Restrict `allowed_classes` for safety. |

**Common `json_encode` flags:**

| Flag | Purpose |
|------|---------|
| `JSON_PRETTY_PRINT` | Human-readable indentation |
| `JSON_UNESCAPED_SLASHES` | Don't escape `/` |
| `JSON_UNESCAPED_UNICODE` | Keep Unicode characters readable |
| `JSON_THROW_ON_ERROR` | Throw `JsonException` on error instead of returning false |
| `JSON_NUMERIC_CHECK` | Encode numeric strings as numbers (use carefully) |

---

## 12. Regular Expressions (PCRE)

PHP uses PCRE (Perl Compatible Regular Expressions). Patterns are wrapped in delimiters like `/pattern/`.

| Function | Syntax | Use | Explanation |
|----------|--------|-----|-------------|
| `preg_match()` | `preg_match('/\d+/', $s, $m)` | Match once | Tests if pattern matches. Returns 1, 0, or false on error. `$m` captures matches. |
| `preg_match_all()` | `preg_match_all('/\w+/', $s, $m)` | Match all | Finds all matches in a string. |
| `preg_replace()` | `preg_replace('/\s+/', ' ', $s)` | Replace by regex | Replaces matches with replacement string/array/callback pattern. |
| `preg_replace_callback()` | `preg_replace_callback('/\d+/', fn($m)=>$m[0]*2, $s)` | Dynamic replace | Uses callback to compute replacement for each match. |
| `preg_split()` | `preg_split('/\s+/', $s)` | Split by regex | Splits string by a regular expression. |
| `preg_grep()` | `preg_grep('/^A/', $arr)` | Filter array | Returns array entries matching the pattern. |
| `preg_quote()` | `preg_quote($userInput, '/')` | Escape regex chars | Escapes special regex characters. **Use when inserting user input into patterns.** |
| `preg_last_error_msg()` | `preg_last_error_msg()` | Regex error | Returns readable error for last PCRE operation. |

**Common pattern tokens:** `.` any char, `\d` digit, `\w` word char, `\s` whitespace, `^` start, `$` end, `+` one or more, `*` zero or more, `?` optional, `[abc]` class, `( )` capture group.

---

## 13. HTTP, Forms, Headers & Input Validation

| Function | Syntax | Use | Explanation |
|----------|--------|-----|-------------|
| `header()` | `header('Location: /home.php'); exit;` | Send HTTP header | Sends a raw HTTP header. Must be called before any output. Use `exit` after redirects. |
| `header_remove()` | `header_remove('X-Powered-By')` | Remove header | Removes a previously set header. |
| `headers_list()` | `headers_list()` | List headers | Returns headers ready to be sent. |
| `headers_sent()` | `headers_sent($file, $line)` | Check output sent | Checks if headers/body were already sent. Useful to avoid "headers already sent" errors. |
| `http_response_code()` | `http_response_code(404)` | Set/get status code | Sets or gets the HTTP response status code. |
| `setcookie()` | `setcookie('theme', 'dark', time()+3600, '/')` | Set cookie | Sends a cookie to the browser. Must be called before output. |
| `filter_input()` | `filter_input(INPUT_GET, 'email', FILTER_VALIDATE_EMAIL)` | Validate external input | Fetches and filters external input from GET/POST/COOKIE/SERVER/ENV. |
| `filter_var()` | `filter_var($email, FILTER_VALIDATE_EMAIL)` | Validate variable | Filters/validates a variable with a specified filter. |
| `filter_input_array()` | `filter_input_array(INPUT_POST, $def)` | Validate many inputs | Applies multiple filters to an input array. |
| `htmlspecialchars()` | `htmlspecialchars($s, ENT_QUOTES, 'UTF-8')` | Escape output | Prevents XSS by encoding special HTML chars. Use on output, not input. |
| `json_encode()` | `json_encode($payload)` | API response body | Encodes data for JSON API responses; pair with `Content-Type: application/json`. |
| `http_build_query()` | `http_build_query($params)` | Build query | Encodes array as URL query string. |
| `parse_url()` | `parse_url($url)` | Parse URL | Extracts URL components safely. |
| `getallheaders()` | `getallheaders()` | Read request headers | Returns all HTTP request headers (Apache/FPM environments; alternatives exist). |

### Common Filter Constants

| Filter | Purpose |
|--------|---------|
| `FILTER_VALIDATE_EMAIL` | Valid email format |
| `FILTER_VALIDATE_URL` | Valid URL |
| `FILTER_VALIDATE_INT` | Integer, with optional min/max options |
| `FILTER_VALIDATE_FLOAT` | Float value |
| `FILTER_VALIDATE_BOOLEAN` | Boolean-like values |
| `FILTER_VALIDATE_IP` | Valid IP address |
| `FILTER_SANITIZE_SPECIAL_CHARS` | Encodes special chars |
| `FILTER_SANITIZE_NUMBER_INT` | Removes non digit/+/- chars |
| `FILTER_DEFAULT` | No filtering (use with caution) |

---

## 14. Sessions & Cookies

Sessions store user state on the server; cookies store small data on the client.

| Function | Syntax | Use | Explanation |
|----------|--------|-----|-------------|
| `session_start()` | `session_start()` | Start/resume session | Creates or resumes a session. Must be called before output and before using `$_SESSION`. |
| `$_SESSION` | `$_SESSION['user_id'] = 42;` | Session storage | Superglobal array for storing session data. |
| `session_id()` | `session_id()` | Get/set session ID | Returns or sets the current session ID. |
| `session_regenerate_id()` | `session_regenerate_id(true)` | Prevent fixation | Regenerates session ID; call after login. `true` deletes old session file. |
| `session_unset()` | `session_unset()` | Clear session vars | Frees all session variables. |
| `session_destroy()` | `session_destroy()` | Destroy session | Destroys session data on server. Usually combined with cookie removal for full logout. |
| `session_name()` | `session_name('MYAPPSESS')` | Session cookie name | Gets/sets session name. |
| `session_status()` | `session_status() === PHP_SESSION_ACTIVE` | Check status | Returns session state: disabled, none, or active. |
| `session_set_cookie_params()` | `session_set_cookie_params([...])` | Cookie settings | Configures session cookie (lifetime, path, domain, secure, httponly, samesite). |
| `session_write_close()` | `session_write_close()` | Release lock | Writes session data and releases lock. Useful for performance on long requests. |
| `setcookie()` | `setcookie('name','val',[...])` | Write cookie | Sets cookie on client. Use `httponly`, `secure`, `samesite` options. |
| `setrawcookie()` | `setrawcookie(...)` | Raw cookie | Like `setcookie` but does not URL-encode value. |

**Secure session/cookie checklist:** use `secure=true` over HTTPS, `httponly=true`, `samesite=Lax/Strict`, regenerate ID on privilege change, and keep session data minimal.

---

## 15. Database — MySQLi

MySQLi provides MySQL-specific access. It supports both procedural and object-oriented styles, and prepared statements.

### Connection & Basic Operations

| Function / Method | Syntax | Use | Explanation |
|-------------------|--------|-----|-------------|
| `mysqli_connect()` | `mysqli_connect($host,$user,$pass,$db)` | Connect | Opens a connection to MySQL. Returns connection object or false. |
| `mysqli_connect_error()` | `mysqli_connect_error()` | Connection error | Returns error message from last connect attempt. |
| `mysqli_set_charset()` | `mysqli_set_charset($conn, 'utf8mb4')` | Set charset | Sets character set. Use `utf8mb4` for full Unicode. |
| `mysqli_query()` | `mysqli_query($conn, $sql)` | Run query | Executes a query. For user input, prefer prepared statements. |
| `mysqli_fetch_assoc()` | `mysqli_fetch_assoc($result)` | Fetch row | Fetches one row as associative array. |
| `mysqli_fetch_all()` | `mysqli_fetch_all($result, MYSQLI_ASSOC)` | Fetch all rows | Fetches all rows at once. |
| `mysqli_num_rows()` | `mysqli_num_rows($result)` | Row count | Number of rows in result set. |
| `mysqli_affected_rows()` | `mysqli_affected_rows($conn)` | Affected rows | Rows changed by INSERT/UPDATE/DELETE. |
| `mysqli_insert_id()` | `mysqli_insert_id($conn)` | Last insert ID | Returns AUTO_INCREMENT ID from last INSERT. |
| `mysqli_real_escape_string()` | `mysqli_real_escape_string($conn, $str)` | Escape string | Escapes special characters. **Prepared statements are preferred.** |
| `mysqli_close()` | `mysqli_close($conn)` | Close connection | Closes DB connection. |

### Prepared Statements (Recommended)

| Function / Method | Syntax | Use | Explanation |
|-------------------|--------|-----|-------------|
| `mysqli_prepare()` | `$stmt = mysqli_prepare($conn, $sql)` | Prepare SQL | Creates prepared statement with placeholders (`?`). Prevents SQL injection when used correctly. |
| `mysqli_stmt_bind_param()` | `mysqli_stmt_bind_param($stmt, 'si', $name, $age)` | Bind input | Binds variables to placeholders. Types: `s` string, `i` int, `d` double, `b` blob. |
| `mysqli_stmt_execute()` | `mysqli_stmt_execute($stmt)` | Execute | Executes prepared statement. |
| `mysqli_stmt_get_result()` | `$res = mysqli_stmt_get_result($stmt)` | Get result set | Gets mysqli_result from executed statement (requires mysqlnd). |
| `mysqli_stmt_bind_result()` | `mysqli_stmt_bind_result($stmt, $id, $name)` | Bind output | Binds result columns to variables. Alternative to `get_result`. |
| `mysqli_stmt_fetch()` | `mysqli_stmt_fetch($stmt)` | Fetch bound row | Fetches next row into bound variables. |
| `mysqli_stmt_close()` | `mysqli_stmt_close($stmt)` | Close statement | Frees statement resources. |

### Transactions

| Function | Use | Explanation |
|----------|-----|-------------|
| `mysqli_begin_transaction()` | Start transaction | Begins a transaction. |
| `mysqli_commit()` | Commit | Saves transaction changes permanently. |
| `mysqli_rollback()` | Rollback | Reverts changes made in current transaction. |
| `mysqli_autocommit()` | Autocommit mode | Enables/disables autocommit. |

**Example — safe prepared query:**

```php
$stmt = mysqli_prepare($conn, "SELECT id, name FROM users WHERE email = ?");
mysqli_stmt_bind_param($stmt, "s", $email);
mysqli_stmt_execute($stmt);
$result = mysqli_stmt_get_result($stmt);
$user = mysqli_fetch_assoc($result);
```

---

## 16. Database — PDO

PDO (PHP Data Objects) provides a consistent interface for many databases. It is generally preferred for portability and clean prepared-statement APIs.

### Core PDO Commands / Methods

| Method / Concept | Syntax | Use | Explanation |
|------------------|--------|-----|-------------|
| `new PDO()` | `new PDO($dsn, $user, $pass, $opts)` | Connect | Creates DB connection. DSN example: `mysql:host=localhost;dbname=app;charset=utf8mb4`. |
| `setAttribute()` | `$pdo->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION)` | Configure | Sets connection behavior. Exception mode is recommended. |
| `prepare()` | `$stmt = $pdo->prepare("SELECT * FROM users WHERE id = :id")` | Prepare statement | Creates parameterized query. Supports named (`:id`) or positional (`?`) placeholders. |
| `execute()` | `$stmt->execute([':id' => $id])` | Execute statement | Runs prepared statement with bound values. |
| `query()` | `$pdo->query("SELECT NOW()")` | Simple query | Runs a simple query directly. **Do not use with untrusted input.** |
| `exec()` | `$pdo->exec($sql)` | Execute statement | Executes SQL and returns affected rows. No result set. |
| `fetch()` | `$stmt->fetch(PDO::FETCH_ASSOC)` | Fetch one row | Retrieves next row from result set. |
| `fetchAll()` | `$stmt->fetchAll(PDO::FETCH_ASSOC)` | Fetch all rows | Retrieves all rows as array. Be careful with large datasets. |
| `fetchColumn()` | `$stmt->fetchColumn()` | Fetch single column | Gets value from a single column in next row. |
| `bindValue()` | `$stmt->bindValue(':id', $id, PDO::PARAM_INT)` | Bind value | Binds a value to parameter at bind time. |
| `bindParam()` | `$stmt->bindParam(':id', $id, PDO::PARAM_INT)` | Bind variable | Binds variable by reference; evaluated at execute time. |
| `lastInsertId()` | `$pdo->lastInsertId()` | Last insert ID | Gets ID of last inserted row. |
| `rowCount()` | `$stmt->rowCount()` | Affected rows | Rows affected by DELETE/INSERT/UPDATE; behavior for SELECT varies by driver. |
| `beginTransaction()` | `$pdo->beginTransaction()` | Start transaction | Begins transaction. |
| `commit()` | `$pdo->commit()` | Commit | Commits transaction. |
| `rollBack()` | `$pdo->rollBack()` | Rollback | Rolls back transaction. |
| `inTransaction()` | `$pdo->inTransaction()` | Transaction state | Checks if currently inside a transaction. |

### Common PDO Fetch Modes

| Mode | Result |
|------|--------|
| `PDO::FETCH_ASSOC` | Associative array by column name |
| `PDO::FETCH_NUM` | Numeric-indexed array |
| `PDO::FETCH_OBJ` | Anonymous object with properties |
| `PDO::FETCH_CLASS` | Instance of specified class |
| `PDO::FETCH_KEY_PAIR` | First column as key, second as value |
| `PDO::FETCH_COLUMN` | Single column values |

**Example — PDO connection and query:**

```php
$pdo = new PDO($dsn, $user, $pass, [
  PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
  PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
]);

$stmt = $pdo->prepare("SELECT * FROM users WHERE email = :email");
$stmt->execute(['email' => $email]);
$user = $stmt->fetch();
```

---

## 17. Object-Oriented PHP & Reflection

### OOP Constructs

| Construct / Keyword | Syntax | Use | Explanation |
|---------------------|--------|-----|-------------|
| `class` | `class User { ... }` | Define class | Blueprint for objects containing properties and methods. |
| `object` / `new` | `$u = new User();` | Instantiate | Creates an object instance from a class. |
| `public/protected/private` | `private $id;` | Visibility | Controls access: public anywhere, protected in class/subclasses, private in defining class only. |
| `__construct()` | `public function __construct($name) {}` | Constructor | Runs automatically when object is created. Used for initialization. |
| `$this` | `$this->name` | Current object | Refers to the current object instance inside methods. |
| `extends` | `class Admin extends User {}` | Inheritance | Child class inherits properties/methods from parent. |
| `parent::` | `parent::__construct()` | Parent access | Calls parent class method/property. |
| `interface` | `interface Logger { public function log($m); }` | Contract | Defines methods a class must implement. |
| `implements` | `class FileLogger implements Logger {}` | Implement interface | Class agrees to provide interface methods. |
| `trait` | `trait T { ... } use T;` | Reuse code | Reuses method sets across classes without inheritance. |
| `abstract` | `abstract class Shape {}` | Base class | Cannot be instantiated; may contain abstract methods that children must implement. |
| `static` | `public static function make() {}` | Class-level member | Belongs to class, not instance. Access with `Class::method()`. |
| `::class` | `User::class` | Class name string | Returns fully qualified class name. Useful for config/autoloading. |
| `namespace` / `use` | `namespace App\Models; use PDO;` | Organize code | Prevents name collisions; `use` imports/aliases names. |
| `enum` | `enum Status { case Active; }` | Enumerated type | PHP 8.1+. Defines a fixed set of possible values. |

### OOP/Reflection Functions

| Function | Syntax | Use | Explanation |
|----------|--------|-----|-------------|
| `class_exists()` | `class_exists('User')` | Class check | Checks if class is defined/autoloadable. |
| `interface_exists()` / `trait_exists()` | `trait_exists('T')` | Type check | Checks interface/trait existence. |
| `method_exists()` | `method_exists($obj, 'save')` | Method check | Checks if object/class has a method. |
| `property_exists()` | `property_exists($obj, 'name')` | Property check | Checks if property exists on object/class. |
| `get_class()` | `get_class($obj)` | Object class | Returns class name of an object. |
| `instanceof` | `$obj instanceof User` | Type test | Checks if object is instance of class/interface. |
| `is_a()` | `is_a($obj, User::class)` | Type test function | Functional equivalent of instanceof; useful in callbacks. |
| `get_object_vars()` | `get_object_vars($obj)` | Object properties | Returns accessible non-static properties of object. |
| `spl_autoload_register()` | `spl_autoload_register($fn)` | Autoloading | Registers autoloader for classes. Foundation of Composer autoloading. |
| `ReflectionClass` | `new ReflectionClass(User::class)` | Introspection | Inspects class structure at runtime (methods, properties, attributes). |

---

## 18. Error Handling, Configuration & Environment

| Function | Syntax | Use | Explanation |
|----------|--------|-----|-------------|
| `error_reporting()` | `error_reporting(E_ALL)` | Error level | Sets which errors are reported. In development, usually `E_ALL`. |
| `ini_set()` | `ini_set('display_errors', '1')` | Runtime config | Sets a PHP configuration option at runtime (if allowed). |
| `ini_get()` | `ini_get('upload_max_filesize')` | Read config | Gets value of a configuration option. |
| `error_log()` | `error_log("Something failed")` | Log error | Sends error message to server log or file. |
| `set_error_handler()` | `set_error_handler($fn)` | Custom error handler | Converts/errors-handles PHP errors with custom function. |
| `set_exception_handler()` | `set_exception_handler($fn)` | Custom exception handler | Handles uncaught exceptions globally. |
| `register_shutdown_function()` | `register_shutdown_function($fn)` | Shutdown hook | Runs function when script ends (including fatal shutdown). |
| `try/catch/finally` | `try { ... } catch (Throwable $e) { ... }` | Handle exceptions | Structured runtime error handling. Catch `Throwable` in PHP 7+ for broad coverage. |
| `throw` | `throw new InvalidArgumentException(...)` | Raise exception | Signals exceptional condition. |
| `debug_backtrace()` | `debug_backtrace()` | Call stack | Returns stack trace array. Useful for debugging/logging. |
| `getenv()` | `getenv('APP_ENV')` | Read env var | Gets environment variable. |
| `putenv()` | `putenv('KEY=value')` | Set env var | Sets environment variable for current process. |
| `phpversion()` | `phpversion()` | PHP version | Returns current PHP version string. |
| `phpinfo()` | `phpinfo()` | Diagnostics | Outputs extensive PHP configuration info. **Never expose in production.** |
| `memory_get_usage()` | `memory_get_usage(true)` | Memory usage | Returns memory used by script. Useful for profiling. |
| `memory_get_peak_usage()` | `memory_get_peak_usage(true)` | Peak memory | Returns peak memory usage. |
| `sys_get_temp_dir()` | `sys_get_temp_dir()` | Temp directory | Returns system temp directory path. |
| `set_time_limit()` | `set_time_limit(60)` | Execution limit | Sets max execution seconds. `0` removes limit (use carefully). |

**Best practice:** In production, log errors and hide display; in development, display errors. Use exceptions for exceptional conditions and validate expected bad input.

---

## 19. Network, cURL & Mail

| Function | Syntax | Use | Explanation |
|----------|--------|-----|-------------|
| `curl_init()` | `$ch = curl_init($url)` | Init cURL | Initializes a cURL session. Core tool for HTTP requests. |
| `curl_setopt()` | `curl_setopt($ch, CURLOPT_RETURNTRANSFER, true)` | Set option | Configures cURL behavior (URL, headers, method, body, timeout, etc.). |
| `curl_setopt_array()` | `curl_setopt_array($ch, [...])` | Set many options | Sets multiple cURL options at once. Cleaner than many `curl_setopt` calls. |
| `curl_exec()` | `$response = curl_exec($ch)` | Execute request | Performs the cURL request. Returns response or false. |
| `curl_getinfo()` | `curl_getinfo($ch, CURLINFO_HTTP_CODE)` | Request info | Gets response metadata like status code, timing, URL. |
| `curl_error()` | `curl_error($ch)` | cURL error | Returns last cURL error string. |
| `curl_close()` | `curl_close($ch)` | Close cURL | Closes cURL handle (no-op in PHP 8.0+ object style, but harmless). |
| `file_get_contents()` | `file_get_contents($url, false, $context)` | Simple HTTP GET | Can fetch URLs when `allow_url_fopen` is enabled. Simple but less flexible than cURL. |
| `stream_context_create()` | `stream_context_create($opts)` | Stream context | Configures stream behavior for HTTP/file operations. |
| `get_headers()` | `get_headers($url, true)` | Fetch headers | Retrieves headers sent by server in response to HTTP request. |
| `mail()` | `mail($to, $subj, $msg, $headers)` | Send mail | Sends email using local mail setup. Simple, but limited; libraries like PHPMailer/Symfony Mailer are often preferred. |
| `dns_get_record()` | `dns_get_record('example.com')` | DNS lookup | Gets DNS records for a hostname. |
| `ip2long()` / `long2ip()` | `ip2long($ip)` | IP conversion | Converts IPv4 between string and integer representation. |

**Minimal cURL example:**

```php
$ch = curl_init('https://api.example.com/data');
curl_setopt_array($ch, [
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_TIMEOUT => 10,
  CURLOPT_HTTPHEADER => ['Accept: application/json'],
]);
$body = curl_exec($ch);
$status = curl_getinfo($ch, CURLINFO_HTTP_CODE);
if ($body === false) { throw new RuntimeException(curl_error($ch)); }
curl_close($ch);
```

---

## 20. Images, Output Buffering & Compression

### Image / GD

| Function | Use | Explanation |
|----------|-----|-------------|
| `imagecreatefromjpeg/png/gif/webp()` | Load image | Creates image resource/object from file. |
| `imagecreatetruecolor()` | Create canvas | Creates a blank true-color image. |
| `imagesx()` / `imagesy()` | Dimensions | Gets image width/height. |
| `imagecopyresampled()` | Resize/resample | High-quality image resize/crop copy. |
| `imagescale()` | Scale | Scales image to new dimensions. |
| `imagejpeg/png/webp()` | Output/save | Outputs image to browser or file. |
| `imagedestroy()` | Free memory | Frees image memory (important in older code; less critical with objects in PHP 8+). |
| `getimagesize()` | Image info | Returns size and type info for an image file. |
| `imagecolorallocate()` | Allocate color | Allocates a color for drawing. |
| `imagettftext()` | Text on image | Writes text using TrueType font. |

### Output Buffering

| Function | Use | Explanation |
|----------|-----|-------------|
| `ob_start()` | Start buffer | Captures output instead of sending it immediately. |
| `ob_get_contents()` | Get buffer | Returns current buffer contents. |
| `ob_get_clean()` | Get and clear | Returns buffer contents and clears buffer. |
| `ob_end_clean()` | Discard buffer | Clears and ends buffer without sending. |
| `ob_end_flush()` | Flush buffer | Sends buffer to output and ends buffering. |
| `ob_get_level()` | Buffer depth | Returns nesting level of output buffering. |

### Compression / Archives

| Function / Class | Use | Explanation |
|------------------|-----|-------------|
| `gzencode()` / `gzdecode()` | Compress/decompress | Gzip-compresses or decodes string data. |
| `gzcompress()` / `gzuncompress()` | Zlib compress | Compress/decompress using zlib format. |
| `gzopen()` / `gzread()` / `gzwrite()` / `gzclose()` | Gzip files | Read/write `.gz` files. |
| `ZipArchive` | ZIP files | Class for creating, reading, and extracting ZIP archives. |

---

## 21. Security Essentials

Security is not one function; it is the correct use of the right functions.

| Concern | Recommended Command/Function | Explanation |
|---------|------------------------------|-------------|
| **SQL Injection** | `PDO::prepare()` + `execute()` / `mysqli_prepare()` | Use prepared statements; never concatenate untrusted input into SQL. |
| **XSS** | `htmlspecialchars($s, ENT_QUOTES, 'UTF-8')` | Escape output in HTML context. |
| **Password storage** | `password_hash()` / `password_verify()` | Use built-in secure password hashing. Never use MD5/SHA1 for passwords. |
| **CSRF** | `random_bytes()` / `bin2hex()` + session token | Generate unpredictable token, store in session, validate on state-changing requests. |
| **Session fixation** | `session_regenerate_id(true)` | Regenerate session ID on login/privilege escalation. |
| **File uploads** | `move_uploaded_file()`, `finfo_file()`, size/type checks | Validate MIME/type/size, store outside web root or with safe names. |
| **Command injection** | `escapeshellarg()` / `escapeshellcmd()` | Escape shell args if shell execution is unavoidable. Better: avoid shell calls. |
| **Path traversal** | `basename()`, `realpath()`, whitelist | Never trust raw file paths from users. |
| **Secrets** | `getenv()` / env config | Keep credentials outside code; do not hardcode secrets. |
| **Untrusted serialization** | `unserialize($s, ['allowed_classes'=>false])` | Avoid unserializing untrusted data; prefer JSON. |

**Example — secure password flow:**

```php
// On registration
$hash = password_hash($password, PASSWORD_DEFAULT);

// On login
if (password_verify($inputPassword, $hashFromDb)) {
    session_regenerate_id(true);
    $_SESSION['user_id'] = $userId;
}
```

---

## 22. PHP CLI Commands

These are terminal commands for working with PHP itself.

| Command | Use | Explanation |
|---------|-----|-------------|
| `php -v` | Check version | Displays installed PHP version. |
| `php -i` | PHP info | Prints phpinfo output in CLI. |
| `php -m` | List modules | Shows compiled/loaded modules/extensions. |
| `php -l file.php` | Lint syntax | Checks a file for syntax errors without executing it. Very useful before commit/deploy. |
| `php -r "echo 1+1;"` | Run inline code | Executes PHP code directly from command line. |
| `php script.php` | Run script | Executes a PHP file in CLI mode. |
| `php -S localhost:8000` | Dev server | Starts PHP's built-in development server in current directory. |
| `php -S localhost:8000 -t public` | Dev server with docroot | Serves from a specific document root. |
| `php --ini` | INI files | Shows loaded configuration file paths. |
| `php -a` | Interactive shell | Starts interactive PHP shell (if available). |
| `composer install` | Install dependencies | Installs PHP packages from `composer.lock` (Composer, not PHP itself, but essential in modern PHP). |
| `composer require vendor/package` | Add dependency | Adds and installs a package via Composer. |

---

## 23. Quick Reference Appendix

### Most-Used Commands by Task

| Task | Go-To Commands / Functions |
|------|----------------------------|
| Output text | `echo`, `print`, `printf` |
| Debug | `var_dump`, `print_r`, `error_log`, `debug_backtrace` |
| Check variable | `isset`, `empty`, `is_*`, `get_debug_type` |
| Work with strings | `trim`, `strlen/m b_strlen`, `str_contains`, `explode/implode`, `sprintf` |
| Work with arrays | `count`, `array_map`, `array_filter`, `array_merge`, `foreach` |
| Handle forms | `$_GET`, `$_POST`, `filter_input`, `htmlspecialchars` |
| Manage sessions | `session_start`, `$_SESSION`, `session_regenerate_id`, `session_destroy` |
| Query database safely | `PDO::prepare`, `execute`, `fetch` |
| Work with JSON | `json_encode`, `json_decode`, `JSON_THROW_ON_ERROR` |
| Handle files | `file_get_contents`, `file_put_contents`, `fopen/fclose`, `pathinfo` |
| Dates | `DateTimeImmutable`, `format`, `date`, `strtotime` |
| HTTP requests | `curl_init`, `curl_setopt_array`, `curl_exec`, `curl_getinfo` |

### Common Pitfalls

| Pitfall | Why it matters | Better practice |
|---------|----------------|-----------------|
| Using `==` everywhere | Type juggling can cause surprising results. | Use `===` / `!==` unless coercion is intentional. |
| Concatenating SQL | Enables SQL injection. | Use prepared statements. |
| Echoing raw user input | Enables XSS. | Escape with `htmlspecialchars()` at output time. |
| Using `md5`/`sha1` for passwords | Fast hashes are unsafe for passwords. | Use `password_hash()` and `password_verify()`. |
| Forgetting `exit` after redirect | Script may continue executing. | Call `exit;` after `header('Location: ...')`. |
| Using `strpos() == false` | Position 0 is falsy. | Use `strpos(...) !== false` or `str_contains()`. |
| Ignoring UTF-8 | `strlen`/`substr` count bytes. | Use `mb_*` functions for multibyte text. |
| Unserializing untrusted data | Can lead to object injection vulnerabilities. | Prefer JSON; restrict `allowed_classes`. |

### Suggested Study Order

1. **Syntax & basics** — variables, echo, operators, conditionals, loops.
2. **Strings & arrays** — the everyday data manipulation tools.
3. **Forms & HTTP** — `$_GET`, `$_POST`, validation, headers.
4. **Sessions & security** — login flow, escaping, password hashing.
5. **Files & JSON** — persistence and data interchange.
6. **Databases** — PDO prepared statements and transactions.
7. **OOP & error handling** — classes, namespaces, exceptions.
8. **CLI & tooling** — `php -l`, built-in server, Composer.

---

*This guide is a curated study reference based on core PHP 8.x behavior and common coursework/practical usage. For exhaustive, version-specific details, consult the official PHP manual: https://www.php.net/manual/en/*
