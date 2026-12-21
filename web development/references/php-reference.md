# PHP Reference — Built-in Functions by Category

> PHP ships **1,000+ built-in functions** (plus thousands more in extensions). Listing every
> one verbatim would be a copy of the manual, not a reference. This is a **curated map of the
> functions you actually use**, grouped by task. Everything here is core PHP 8.x unless noted.

---

## 0. Superglobals & Magic Constants (not functions, but essential)

`$_GET`, `$_POST`, `$_REQUEST`, `$_FILES`, `$_COOKIE`, `$_SESSION`, `$_SERVER`, `$_ENV`,
`$GLOBALS`.
`__LINE__`, `__FILE__`, `__DIR__`, `__FUNCTION__`, `__CLASS__`, `__METHOD__`,
`__NAMESPACE__`, `__TRAIT__`.

---

## 1. Strings

**Case:** `strtolower`, `strtoupper`, `ucfirst`, `ucwords`, `lcfirst`,
`mb_strtolower`, `mb_strtoupper`.

**Trim/pad:** `trim`, `ltrim`, `rtrim`, `chop`, `str_pad`, `str_repeat`.

**Search/replace:** `strpos`, `stripos`, `strrpos`, `strripos`, `str_contains`,
`str_starts_with`, `str_ends_with`, `strstr`, `stristr`, `strrchr`, `substr`,
`substr_count`, `substr_replace`, `str_replace`, `str_ireplace`, `strtr`,
`preg_replace` (see regex), `similar_text`, `levenshtein`, `soundex`, `metaphone`,
`strcmp`, `strcasecmp`, `strncmp`, `strncasecmp`, `strnatcmp`, `strcoll`.

**Split/join:** `explode`, `implode`/`join`, `str_split`, `chunk_split`, `str_getcsv`,
`preg_split`, `wordwrap`.

**Format:** `sprintf`, `printf`, `vprintf`, `vsprintf`, `number_format`, `nl2br`,
`strrev`, `str_word_count`, `count_chars`, `lcfirst`, `ucwords`.

**HTML/escaping:** `htmlspecialchars`, `htmlentities`, `html_entity_decode`,
`strip_tags`, `addslashes`, `stripslashes`, `quotemeta`, `urlencode`, `urldecode`,
`rawurlencode`, `rawurldecode`, `http_build_query`, `parse_str`, `parse_url`,
`addcslashes`, `stripcslashes`.

**Encoding/crypto helpers:** `base64_encode`, `base64_decode`, `bin2hex`, `hex2bin`,
`convert_uuencode`, `quoted_printable_encode`, `md5`, `sha1`, `crc32`, `hash`,
`hash_hmac`, `hash_equals`, `password_hash`, `password_verify`, `password_needs_rehash`,
`crypt`, `random_bytes`, `openssl_encrypt`, `openssl_decrypt`.

**Chars:** `chr`, `ord`, `mb_chr`, `mb_ord`, `mb_strlen`, `mb_substr`, `mb_strpos`,
`mb_convert_encoding`, `iconv`.

---

## 2. Arrays

**Build/convert:** `array`, `range`, `array_fill`, `array_fill_keys`, `array_combine`,
`array_flip`, `array_pad`, `array_chunk`, `array_column`, `array_reverse`,
`array_slice`, `compact`, `extract`, `array_values`, `array_keys`.

**Inspect:** `count`/`sizeof`, `array_key_exists`, `key_exists`, `in_array`,
`array_search`, `array_key_first`, `array_key_last`, `array_is_list`,
`array_count_values`, `array_sum`, `array_product`, `array_unique`,
`array_intersect`, `array_intersect_key`, `array_diff`, `array_diff_key`,
`array_diff_assoc`, `array_udiff`, `array_uintersect`.

**Modify:** `array_push`, `array_pop`, `array_shift`, `array_unshift`, `array_splice`,
`array_merge`, `array_merge_recursive`, `array_replace`, `array_walk`,
`array_walk_recursive`, `array_map`, `array_filter`, `array_reduce`, `array_search`.

**Sort:** `sort`, `rsort`, `asort`, `arsort`, `ksort`, `krsort`, `usort`, `uasort`,
`uksort`, `natsort`, `natcasesort`, `shuffle`, `array_multisort`, `array_rand`.

**Iterate:** `current`, `next`, `prev`, `reset`, `end`, `key`, `each` (removed in 8.0),
`iterator_to_array`, `array_map`, `array_walk`, `array_reduce`.

**Destructure:** `list()` / `[$a, $b] = $arr;`.

---

## 3. Math

`abs`, `ceil`, `floor`, `round`, `fmod`, `intdiv`, `fdiv`, `max`, `min`, `pow`, `sqrt`,
`exp`, `expm1`, `log`, `log10`, `log1p`, `sin`, `cos`, `tan`, `asin`, `acos`, `atan`,
`atan2`, `sinh`, `cosh`, `tanh`, `asinh`, `acosh`, `atanh`, `deg2rad`, `rad2deg`, `pi`,
`hypot`, `is_nan`, `is_infinite`, `is_finite`.

**Random:** `rand`, `srand`, `getrandmax`, `mt_rand`, `mt_srand`, `mt_getrandmax`,
`random_int`, `random_bytes`.

**Base conversion:** `base_convert`, `bindec`, `decbin`, `hexdec`, `dechex`, `octdec`,
`decoct`.

---

## 4. Variables, Types & Debugging

`gettype`, `settype`, `get_debug_type`, `var_dump`, `var_export`, `print_r`, `debug_zval_dump`,
`serialize`, `unserialize`, `json_encode`, `json_decode`.

**Checks:** `is_null`, `is_bool`, `is_int`, `is_float`, `is_string`, `is_array`,
`is_object`, `is_callable`, `is_iterable`, `is_numeric`, `is_scalar`, `is_resource`,
`isset`, `empty`, `unset`.

**Casts:** `intval`, `floatval`, `strval`, `boolval`, `settype`.

**Constants:** `define`, `defined`, `constant`, `get_defined_constants`,
`get_defined_vars`, `get_defined_functions`, `get_declared_classes`.

---

## 5. Functions & Callables

`call_user_func`, `call_user_func_array`, `func_get_args`, `func_num_args`,
`func_get_arg`, `function_exists`, `method_exists`, `is_callable`,
`create_function` (removed in 8.0), `Closure::bind`, arrow functions `fn() => ...`,
first-class callable syntax `strlen(...)`.

---

## 6. Files & Filesystem

**Read/write:** `fopen`, `fclose`, `fread`, `fwrite`/`fputs`, `fgets`, `fgetc`, `feof`,
`fseek`, `ftell`, `rewind`, `fflush`, `flock`, `file_get_contents`, `file_put_contents`,
`file`, `readfile`, `fpassthru`, `stream_get_contents`.

**CSV:** `fgetcsv`, `fputcsv`, `str_getcsv`.

**Paths/info:** `file_exists`, `is_file`, `is_dir`, `is_readable`, `is_writable`,
`is_executable`, `filesize`, `filemtime`, `fileatime`, `filectime`, `filetype`,
`fileperms`, `pathinfo`, `basename`, `dirname`, `realpath`, `realpath_cache_get`,
`fnmatch`, `glob`, `stat`, `lstat`, `disk_free_space`, `disk_total_space`.

**Manipulate:** `unlink`, `rename`, `copy`, `mkdir`, `rmdir`, `touch`, `chmod`, `chown`,
`chgrp`, `link`, `symlink`, `readlink`, `tempnam`, `tmpfile`, `move_uploaded_file`,
`is_uploaded_file`.

**Directories:** `scandir`, `opendir`, `readdir`, `closedir`, `rewinddir`, `chdir`,
`getcwd`, `dir`.

**INI / MIME:** `parse_ini_file`, `parse_ini_string`, `mime_content_type`, `finfo_open`,
`finfo_file`, `finfo_close`.

---

## 7. Date & Time

**Procedural:** `date`, `gmdate`, `idate`, `time`, `microtime`, `hrtime`, `mktime`,
`gmmktime`, `strtotime`, `checkdate`, `getdate`, `localtime`,
`date_default_timezone_set`, `date_default_timezone_get`, `date_format`,
`date_create`, `date_create_from_format`, `date_diff`, `date_add`, `date_sub`,
`date_modify`, `date_parse`, `date_parse_from_format`, `cal_days_in_month`,
`easter_date`.

**OOP (preferred):** `DateTime`, `DateTimeImmutable`, `DateTimeZone`, `DateInterval`,
`DatePeriod`, `IntlDateFormatter`.

---

## 8. JSON

`json_encode`, `json_decode`, `json_last_error`, `json_last_error_msg`, `json_validate`.
Flags: `JSON_PRETTY_PRINT`, `JSON_UNESCAPED_SLASHES`, `JSON_UNESCAPED_UNICODE`,
`JSON_THROW_ON_ERROR`, `JSON_NUMERIC_CHECK`.

---

## 9. Regular Expressions (PCRE)

`preg_match`, `preg_match_all`, `preg_replace`, `preg_replace_callback`,
`preg_replace_callback_array`, `preg_filter`, `preg_split`, `preg_grep`, `preg_quote`,
`preg_last_error`, `preg_last_error_msg`.

---

## 10. Sessions & Cookies

**Session:** `session_start`, `session_destroy`, `session_unset`, `session_id`,
`session_name`, `session_regenerate_id`, `session_status`, `session_set_cookie_params`,
`session_get_cookie_params`, `session_save_path`, `session_write_close`, `session_abort`,
`session_gc`, `session_encode`, `session_decode`.

**Cookies:** `setcookie`, `setrawcookie`.

---

## 11. HTTP, Headers & Input

`header`, `header_remove`, `headers_list`, `headers_sent`, `http_response_code`,
`getallheaders`, `get_headers`, `http_build_query`, `parse_str`, `parse_url`,
`rawurldecode`, `urldecode`, `filter_input`, `filter_input_array`, `filter_var`,
`filter_var_array`, `filter_has_var`, `filter_list`.

**Common filters:** `FILTER_VALIDATE_EMAIL`, `FILTER_VALIDATE_URL`,
`FILTER_VALIDATE_INT`, `FILTER_VALIDATE_FLOAT`, `FILTER_VALIDATE_BOOLEAN`,
`FILTER_VALIDATE_IP`, `FILTER_VALIDATE_DOMAIN`, `FILTER_SANITIZE_SPECIAL_CHARS`,
`FILTER_SANITIZE_NUMBER_INT`, `FILTER_DEFAULT`.

---

## 12. Classes, OOP & Reflection

`class_exists`, `interface_exists`, `trait_exists`, `enum_exists`, `method_exists`,
`property_exists`, `get_class`, `get_parent_class`, `get_object_vars`,
`get_class_methods`, `get_class_vars`, `is_a`, `is_subclass_of`, `class_implements`,
`class_uses`, `spl_object_hash`, `spl_object_id`, `spl_autoload_register`,
`spl_autoload_unregister`, `spl_autoload_functions`.

**Reflection:** `ReflectionClass`, `ReflectionObject`, `ReflectionMethod`,
`ReflectionProperty`, `ReflectionFunction`, `ReflectionParameter`,
`ReflectionNamedType`, `ReflectionAttribute`, `ReflectionEnum`,
`ReflectionExtension`.

---

## 13. Database — MySQLi

**Connection:** `mysqli_connect`, `mysqli_init`, `mysqli_real_connect`, `mysqli_close`,
`mysqli_connect_error`, `mysqli_connect_errno`, `mysqli_select_db`.

**Queries:** `mysqli_query`, `mysqli_multi_query`, `mysqli_prepare`, `mysqli_execute`,
`mysqli_stmt_init`, `mysqli_real_escape_string`, `mysqli_escape_string`.

**Results:** `mysqli_fetch_assoc`, `mysqli_fetch_array`, `mysqli_fetch_row`,
`mysqli_fetch_object`, `mysqli_fetch_all`, `mysqli_num_rows`, `mysqli_affected_rows`,
`mysqli_insert_id`, `mysqli_free_result`, `mysqli_data_seek`.

**Transactions:** `mysqli_begin_transaction`, `mysqli_commit`, `mysqli_rollback`,
`mysqli_autocommit`.

**Statements:** `mysqli_stmt_prepare`, `mysqli_stmt_bind_param`, `mysqli_stmt_execute`,
`mysqli_stmt_bind_result`, `mysqli_stmt_fetch`, `mysqli_stmt_get_result`,
`mysqli_stmt_close`, `mysqli_stmt_error`.

## 14. Database — PDO

**Construct:** `new PDO($dsn, $user, $pass, $options)`.
**Methods:** `prepare`, `execute`, `query`, `exec`, `fetch`, `fetchAll`, `fetchColumn`,
`fetchObject`, `bindParam`, `bindValue`, `lastInsertId`, `rowCount`, `beginTransaction`,
`commit`, `rollBack`, `setAttribute`, `getAttribute`, `quote`, `errorInfo`, `errorCode`.
**Fetch modes:** `PDO::FETCH_ASSOC`, `FETCH_NUM`, `FETCH_BOTH`, `FETCH_OBJ`,
`FETCH_CLASS`, `FETCH_KEY_PAIR`, `FETCH_COLUMN`, `FETCH_GROUP`.

---

## 15. Network & HTTP Clients

`curl_init`, `curl_setopt`, `curl_setopt_array`, `curl_exec`, `curl_close`,
`curl_error`, `curl_errno`, `curl_getinfo`, `curl_multi_init`, `curl_multi_add_handle`,
`curl_multi_exec`, `curl_multi_select`, `curl_multi_getcontent`, `curl_multi_close`,
`fsockopen`, `pfsockopen`, `stream_context_create`, `stream_socket_client`,
`get_headers`, `dns_get_record`, `gethostbyname`, `gethostbyaddr`, `gethostname`,
`ip2long`, `long2ip`, `mail`.

---

## 16. Images (GD)

`imagecreate`, `imagecreatetruecolor`, `imagecreatefromjpeg`, `imagecreatefrompng`,
`imagecreatefromgif`, `imagecreatefromwebp`, `imagejpeg`, `imagepng`, `imagegif`,
`imagewebp`, `imagedestroy`, `imagecopy`, `imagecopyresampled`, `imagecopymerge`,
`imagesx`, `imagesy`, `imagecolorallocate`, `imagecolorat`, `imagestring`,
`imagettftext`, `imagefilter`, `imagecrop`, `imagescale`, `imagerotate`,
`getimagesize`, `exif_read_data`.

**Imagick:** `new Imagick()`, `readImage`, `resizeImage`, `cropImage`, `writeImage`,
`getImageBlob`, `setImageFormat`.

---

## 17. Output Buffering

`ob_start`, `ob_get_contents`, `ob_get_clean`, `ob_end_clean`, `ob_end_flush`,
`ob_flush`, `ob_get_level`, `ob_get_length`, `ob_list_handlers`, `flush`.

---

## 18. Error Handling & Environment

`error_reporting`, `ini_set`, `ini_get`, `ini_restore`, `error_log`, `error_get_last`,
`set_error_handler`, `restore_error_handler`, `set_exception_handler`,
`restore_exception_handler`, `register_shutdown_function`, `trigger_error`,
`debug_backtrace`, `debug_print_backtrace`, `assert`, `getenv`, `putenv`,
`php_uname`, `phpversion`, `phpinfo`, `php_sapi_name`, `memory_get_usage`,
`memory_get_peak_usage`, `gc_collect_cycles`, `set_time_limit`, `ignore_user_abort`,
`connection_status`, `sys_get_temp_dir`, `getmypid`.

---

## 19. Process Execution & Shell

`exec`, `shell_exec`, `system`, `passthru`, `proc_open`, `proc_close`,
`proc_get_status`, `popen`, `pclose`, `escapeshellarg`, `escapeshellcmd`.

> Never pass unsanitized user input to these.

---

## 20. Serialization, Hashing & Compression

`serialize`, `unserialize`, `json_encode`, `json_decode`, `igbinary_serialize`,
`md5`, `md5_file`, `sha1`, `sha1_file`, `hash`, `hash_file`, `hash_hmac`,
`hash_equals`, `crc32`, `base64_encode`, `base64_decode`, `gzencode`, `gzdecode`,
`gzcompress`, `gzuncompress`, `gzopen`, `gzread`, `gzwrite`, `gzclose`, `zip_open`,
`ZipArchive`.

---

## 21. Misc Useful Functions

`uniqid`, `sleep`, `usleep`, `time_nanosleep`, `time_sleep_until`, `str_word_count`,
`highlight_string`, `highlight_file`, `php_strip_whitespace`, `token_get_all`,
`pack`, `unpack`, `setlocale`, `localeconv`, `iconv`, `mb_detect_encoding`,
`array_is_list`, `get_resource_type`, `spl_object_id`, `enum_exists`,
`constant`, `define`.

---

## 22. PDO/mysqli vs. Framework Note

Modern PHP projects usually wrap these in a framework (Laravel, Symfony) or an ORM
(Eloquent, Doctrine). But every framework ultimately calls the functions above —
learning them is what makes the framework understandable.
