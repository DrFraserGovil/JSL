# JSL: index for coding agents

The JSL (Jack Standard Library) is a C++20 utility library: strings, vectors, file IO, logging, terminal formatting, command-line/config parsing, timing, and async (thread pools, sockets, file/input watchers).

**How to use this file:** find the function or class you need (search for a keyword, or read just the relevant module section below), then open **only that header** for full details. Do not read the whole library. Headers in `include/JSL/` contain declarations plus doc comments (params, returns, warnings); implementations are in `src/` and are rarely needed. The headers are authoritative. The `.rst` pages in `docs/docfiles/` have longer prose and usage examples, but their `:file:` hints are sometimes out of date.

## Including and linking

- `#include <JSL.h>` pulls in everything. Per-module umbrellas such as `#include <JSL/Strings.h>` and single headers such as `#include <JSL/Strings/Trim.h>` also work; every header can be included on its own.
- CMake target `JSL` (a static library, C++20). In consuming projects the build is usually already set up: just include and call.
- `JSL.h` defines `JSL_ACTIVE`, so other code can `#ifdef` on it.

## Conventions and gotchas

- **Namespaces don't match directory names**: `Strings/` → `JSL::String`, `Vectors/` → `JSL::Vector`, `Concepts/` → `JSL::Concept`. Use the module map below.
- **Naming**: free functions are `camelCase` (`trim`, `split`, `makeFrom`); classes, member functions and member variables are `PascalCase` (`Directory::Snapshot`, `SearchResult::Found`); macros and global enums are `SNAKE_CASE`. Some older functions break this (`ParseTo`, `FindAll`, `FindAllWhere`); the index shows the real spellings.
- **`foo` vs `foo_view`**: snake_case pairs such as `trim`/`trim_view` and `split`/`split_view` differ in return type. `foo` returns an owning `std::string`; `foo_view` returns a `std::string_view` into the input, which dangles once the input string is destroyed.
- **Conversions**: `JSL::String::makeFrom(x)` turns (almost) anything into a string, recursing into ranges, tuples, optionals and smart pointers (empty values become `JSL_NULL_STRING`). `JSL::String::ParseTo<T>(sv)` goes the other way, string → T, including numerics, durations and delimited containers. `JSL::Vector::cast<To>(container)` applies either of these element-wise. `Interface::Config` and `CommandLine` parse values with `ParseTo`, so any type `ParseTo` handles works there too.
- **Searching**: `JSL::Vector::find` returns a `SearchResult` that converts to `bool` (found?) and to `size_t` (index; `NotFound` if absent).
- **Logging**: `LOG(level) << a << b;` streams like `std::cout`. Levels are the **global** enum `ERROR, WARN, INFO, DEBUG` (no namespace). If the level is filtered out, the streamed expressions are not evaluated. Settings live in the singleton `JSL::Log::Global()` (e.g. `JSL::Log::Global().SetLevel(...)`); `JSL::Log::Indent` raises the indent while it is in scope. `LOG` is a global macro: define `JSL_REMOVE_LOG` before including `JSL.h` to leave it out.
- **Globals**: global settings use a `Global()` Meyers singleton in the relevant namespace.
- Anything in a `...::internal` namespace or `include/JSL/internal/` is private; it is left out of this index.

<!-- GENERATED API INDEX: everything below this line is overwritten by docs/generate_llms.py -->

## Module map

- **Strings** — namespace `JSL::String`; umbrella `#include "JSL/Strings.h"`; 8 headers with API
- **Vectors** — namespace `JSL::Vector`; umbrella `#include "JSL/Vectors.h"`; 5 headers with API
- **IO** — namespace `JSL::IO`, `JSL::IO::Pipe`, `JSL::IO::VaultWriter`; umbrella `#include "JSL/IO.h"`; 10 headers with API
- **Log** — namespace `JSL::Log`; umbrella `#include "JSL/Log.h"`; 4 headers with API
- **Display** — namespace `JSL::Display`, `JSL::Display::Progress`; umbrella `#include "JSL/Display.h"`; 4 headers with API
- **Interface** — namespace `JSL::Interface`, `JSL::Interface::ConsoleHelper`; umbrella `#include "JSL/Interface.h"`; 9 headers with API
- **Time** — namespace `JSL::Time`; umbrella `#include "JSL/Time.h"`; 2 headers with API
- **Async** — namespace `JSL::Async`, `JSL::Async::Socket`, `JSL::Async::Watcher`; umbrella `#include "JSL/Async.h"`; 9 headers with API
- **Concepts** — namespace `JSL::Concept`; umbrella `#include "JSL/Concepts.h"`; 6 headers with API
- **(top level)** — namespace —; 1 headers with API

## API by header

Paths are relative to `include/`. Each header has full doc comments (params, returns, warnings): read it for details.

### Strings

#### `JSL/Strings/Cases.h`
Namespace: `JSL::String`

- `void toUpper(std::string &input)` — Mutate an input string in-place to all-capitals.
- `std::string getUpper(std::string_view input)` — Return a copy of an input string which is in all-capitals.
- `void toLower(std::string &input)` — Mutate an input string in-place to all-lowercase.
- `std::string getLower(std::string_view input)` — Return a copy of an input string which is in all-lowercase.
- `bool iEquals(std::string_view a, std::string_view b)` — Performs a case-insensitive equality check on two strings

#### `JSL/Strings/MakeFrom.h`
Namespace: `JSL::String`

- `template<class T> std::string makeFrom(const T &obj)` — Basic template for the makeFrom class of functions.
- `template<typename T> requires JSL::Concept::StringLike<T> std::string makeFrom(const T &obj)` — A basic wrapper around a direct string-construction, simply to provide a unified interface.
- `template<> std::string makeFrom(const char &ltr)` — Converts single chars into strings.
- `template<typename T> requires std::floating_point<T> std::string makeFrom(const T &num, int precision, std::chars_format fmt=std::chars_format::general)` — Converts floating point types into a string with a specified format.
- `template<typename T> requires JSL::Concept::Integer<T> std::string makeFrom(const T &val, int precision, std::chars_format fmt=std::chars_format::scientific)` — Converts integral types into a string with a specified format.
- `template<typename T> requires JSL::Concept::Numeric<T> std::string makeFrom(const T &num)` — Converts any numeric type into a string.
- `template<> std::string makeFrom(const bool &bln)` — Converts booleans into strings.
- `template<typename T> requires JSL::Concept::NonStringRange<T> std::string makeFrom(const T &vec)` — Converts an iterable range into a string, recursively converting the contained objects.
- `template<typename T> requires JSL::Concept::TupleLike<T> std::string makeFrom(const T &tpl)` — Converts a tuple into a string, recursively converting the contained objects.
- `template<typename T> requires JSL::Concept::OptionalLike<T> std::string makeFrom(const T &opt)` — Converts an optional-value into a string, returning either the value (if it exists), or the NULL STRING.
- `template<typename T> requires JSL::Concept::SmartPtr<T> std::string makeFrom(const T &ptr)` — Converts the value held by a smart pointer a into a string, returning either the value (if it exists), or the NULL STRING.
- concept `template<typename T> JSL::String::CanMakeFrom`

#### `JSL/Strings/ParseTo.h`
Namespace: `JSL::String`

- `template<class T> T ParseTo(std::string_view sv)` — The default template for parsing a string into a generic type.
- `template<typename T> requires JSL::Concept::Numeric<T> T ParseTo(std::string_view sv)` — Parses strings into numeric types.
- `template<typename T> requires JSL::Concept::DurationLike<T> T ParseTo(std::string_view sv)` — Parses strings into std::chrono::duration objects.
- `template<> char ParseTo(std::string_view sv)`
- `template<> bool ParseTo(std::string_view sv)`
- `template<typename T> requires JSL::Concept::NonStringRange<T> T ParseTo(std::string_view sv)`
- `template<typename T> requires JSL::Concept::TupleLike<T> T ParseTo(std::string_view sv)`
- `template<typename T> requires JSL::Concept::TupleLike<T> T ParseTo(std::string_view sv, std::string_view delim)`
- `template<typename T> requires JSL::Concept::OptionalLike<T> T ParseTo(std::string_view sv)`
- `template<typename T> requires JSL::Concept::UniquePtr<T> T ParseTo(std::string_view sv)`
- `template<typename T> requires JSL::Concept::SharedPtr<T> T ParseTo(std::string_view sv)`
- `template<typename T> requires JSL::Concept::NonStringRange<T> T ParseTo(std::string_view sv, std::string_view delimiter)`

#### `JSL/Strings/SerialiserHelpers.h`

- macro `JSL_NULL_STRING` — The string value used to indicate that a string represents an std::optional or a smart pointer that does not contain a value (either std::nullopt or std::null)

#### `JSL/Strings/Split.h`
Namespace: `JSL::String`

- `std::vector<std::string_view> split_view(std::string_view input, std::string_view delimiter)` — Splits a string into a vector, with each element indicated by the delimiter string.
- `std::vector<std::string> split(std::string_view input, std::string_view delimiter)` — As with split_view, with the exception that the values are cast to strings, and hence persist after the original input has passed out of scope.

#### `JSL/Strings/Stitch.h`
Namespace: `JSL::String`

- `template<JSL::Concept::IndexableRange container> std::string stitch(const container &vec, size_t begin, size_t end, std::string_view delim)` — Stitch together the contents of a vector into a string separated by a custom delimiter.
- `template<JSL::Concept::SearchableRange container> std::string stitch(const container &vec, std::string_view delim)` — Stitch together the contents of a vector into a string separated by a custom delimiter.

#### `JSL/Strings/Trim.h`
Namespace: `JSL::String`

- `std::string_view trim_view(std::string_view sv)` — Removes leading or trailing whitespace from a string_view
- `std::string trim(std::string_view sv)` — Removes leading or trailing whitespace from a string_view
- `std::string_view trim_view(std::string_view sv, std::string_view commentIndicator)` — Removes leading or trailing whitespace from a string_view and trims any 'comments' from the string.
- `std::string trim(std::string_view sv, std::string_view commentIndicator)` — Removes leading or trailing whitespace from a string_view and trims any 'comments' from the string.

#### `JSL/Strings/Wrap.h`
Namespace: `JSL::String`

- `size_t trueSize(std::string_view str, size_t tabSize)` — Returns the true width of a string, taking into account tab characters and escape sequences.
- `size_t trueSize(std::string_view str)` — Returns the true width of a string, taking into account tab characters and escape sequences.
- `std::vector<std::string> wrap(std::string_view str, size_t width)` — Breaks a string up into chunks of a specified render size, breaking at whitespace.
- `std::string wrapToString(std::string_view str, size_t width, std::string_view delim="\n")` — Breaks a string up into chunks of a specified render size, breaking at whitespace, and then joining the lines with the delimiter character.
- `std::string tableFormat(const std::vector<std::string_view> &input, std::vector<size_t> widths, std::string_view delimiter=" ", std::string_view endCap="")` — Formats a set of input strings as columns in a table, wrapping them to the column width, and inserting whitespace to ensure both horizontal and vertical alignment.
- `std::string tableFormat(const std::vector<std::string_view> &input, size_t width, std::string_view delimiter="", std::string_view endCap="")` — Formats a set of input strings as columns in a table, wrapping them to the column width, and inserting whitespace to ensure both horizontal and vertical alignment.

### Vectors

#### `JSL/Vectors/Cast.h`
Namespace: `JSL::Vector`

- `template<typename To, template<typename...> typename Container, typename From, typename... Args> requires (!std::convertible_to<To,std::string> && !std::convertible_to<From,std::string> && std::constructible_from<To,From>) Container<To> cast(const Container<From, Args...> &src)` — A generalisation of static_cast to STL containers; generates a new object which contains a casting of the original internal type.
- `template<typename To, template<typename...> typename Container, typename From, typename... Args> requires (std::convertible_to<To,std::string> && !std::convertible_to<From,std::string> ) Container<To> cast(const Container<From, Args...> &src)` — A generalisation of the JSL::String::makeFrom routine, applied to STL containers.
- `template<typename To, template<typename...> typename Container, typename From, typename... Args> requires (std::convertible_to<From,std::string> ) Container<To> cast(const Container<From, Args...> &src)` — A generalisation of the JSL::String::ParseTo routine, applied to STL containers.

#### `JSL/Vectors/Join.h`
Namespace: `JSL::Vector`

- `template<class T> void append(std::vector<T> &a, const std::vector<T> &b)` — Insert a copy of a vector at the end of a target vector.
- `template<class T> void prepend(std::vector<T> &a, const std::vector<T> &b)` — Insert a copy of a vector at the beginning of a target vector.
- `template<class T> std::vector<T> concat(const std::vector<T> &a, const std::vector<T> &b)` — Create a new vector which is the concatenation of the inputs.

#### `JSL/Vectors/Range.h`
Namespace: `JSL::Vector`

- `template<Concept::SearchableRange R = std::vector<double>> requires std::convertible_to<double, JSL::Concept::RangeInternalType<R>> R range(double begin, double end, size_t resolution=100)` — Generates a vector of doubles evenly spaced on the domain (begin,end)

#### `JSL/Vectors/Search.h`
Namespace: `JSL::Vector`

- `constexpr size_t JSL::Vector::NotFound` — A signal that an element was not in the targeted array.
- struct `JSL::Vector::SearchResult` — A container for storing search results, which can act simultaneously as the signal that a result was found, and as the index itself, with minimal friction.
    - `bool Found` — True if the searched value exists within the input.
    - `size_t Index` — The index that the value can be found at (if it exists), else is NotFound.
    - `operator bool() const` — An explicit cast for converting the object into a boolean.
    - `operator size_t() const` — An implicit cast for converting the object into an index, allowing the object to be treated as a size_t object wherever it can.
- `template<typename T, JSL::Concept::SearchableRange R> requires std::equality_comparable_with<T, JSL::Concept::RangeInternalType<R>> SearchResult find(const R &vec, const T &target)` — Gets the first id such that vec[id] == target.
- `template<Concept::SearchableRange R, class Predicate> SearchResult findWhere(const R &vec, Predicate checker)` — Finds the first id such that checker(vec[id]) == true
- `SearchResult find(const std::vector<double> &vec, double target, double tolerance)` — An override for the general find algorithm for floating point values where exact equality is a dubious concept.
- `template<typename T, Concept::SearchableRange R> requires std::equality_comparable_with<T, JSL::Concept::RangeInternalType<R>> bool contains(const R &vec, const T &target)` — Detect if a container contains a specified value.

#### `JSL/Vectors/SearchAll.h`
Namespace: `JSL::Vector`

- `template<Concept::SearchableRange R, class Predicate> requires std::indirect_unary_predicate<Predicate, std::ranges::iterator_t<const R>> std::vector<size_t> FindAllWhere(const R &vec, Predicate checker)`
- `template<typename T, Concept::SearchableRange R> requires std::convertible_to<T, JSL::Concept::RangeInternalType<R>> std::vector<size_t> FindAll(const R &vec, const T &target)` — Finds the indices of all matching values within the target.
- `template<Concept::SearchableRange R> requires std::convertible_to<double, JSL::Concept::RangeInternalType<R>> std::vector<size_t> FindAll(const R &vec, double target, double tolerance)` — Finds the indices of all matching values within the target up to the specified tolerance.

### IO

#### `JSL/IO/Directory.h`
Namespace: `JSL::IO`

- struct `JSL::IO::FileMetadata`
    - `std::filesystem::path Path`
    - `std::filesystem::file_time_type LastWrite`
    - `uintmax_t Size`
    - `auto operator<=>(const FileMetadata &other) const`
- class `JSL::IO::Directory` — An object-oriented interface for the locale-independent std::filesystem library, allowing querying and searching of a specified directory and its contents.
    - `std::filesystem::path Path` — The filepath of the directory.
    - `std::set< Directory > Directories` — A list of paths for which std::filesystem::is_directory() returned true.
    - `std::set< std::filesystem::path > Files` — A list of files for which std::filesystem::is_regular_file returned true.
    - `std::set< FileMetadata > MetaData`
    - `std::set< std::filesystem::path > Others` — A list of objects which are neither directories or regular files.
    - `std::set< std::filesystem::path > Unreadable` — A list of objects which were found but could not be inspected, usually for lack of permissions.
    - `static Directory Snapshot(const std::filesystem::path &target, bool recursive=false)` — Construct a Directory object representing a snapshot of the current contents of a directory.
    - `static Directory Snapshot(const std::filesystem::path &target, size_t maxDepth)` — Constructs a Directory object representing a snapshot of a single directory and all its contents, automatically recursing up to a specified limit.
    - `static Directory Snapshot(const std::filesystem::path &target, std::regex excludePattern, size_t maxDepth=-1)` — Constructs a Directory object representing a snapshot of a single directory and all its contents, automatically recursing up to a specified limit, and ignoring specified files.
    - `template<class T> requires std::convertible_to<T, std::string> static Directory Snapshot(const std::filesystem::path &target, T &excludePattern, size_t maxDepth=-1)` — Constructs a Directory object representing a snapshot of a single directory and all its contents, automatically recursing up to a specified limit, and ignoring specified files.
    - `template<class T> requires std::convertible_to<T, std::string> static Directory Snapshot(const std::filesystem::path &target, std::vector<T> excludePattern, size_t maxDepth=-1)`
    - `static Directory Empty()`
    - `static std::set<std::filesystem::path> list(std::filesystem::path target, bool recursive=false)` — A wrapper around Directory::Snapshot(target,recursive).ListFiles()
    - `static std::set<std::filesystem::path> match(std::filesystem::path trget, std::string matchPattern, bool recursive=false)` — A wrapper around Directory::Snapshot(target,recursive).MatchFiles(matchPattern)
    - `void Rescan(bool recursive=false)` — Resets the directory and re-initialises it with the new recursion directive.
    - `void Rescan(size_t maxDepth)` — Resets the directory and re-initialises it with the new recursion directive.
    - `void Rescan(std::regex excludePattern, size_t maxDepth=-1)` — Resets the directory and re-initialises it with the new recursion directive.
    - `template<class T> requires std::convertible_to<T, std::string> void Rescan(T &excludePattern, size_t maxDepth=-1)` — Resets the directory and re-initialises it with the new recursion directive.
    - `std::set<std::filesystem::path> ListFiles(bool useRecursion=true, bool includeOthers=false) const` — Get a list of the file-object within the current snapshot.
    - `std::set<FileMetadata> ListMetadata(bool useRecursion=true) const` — Get a list of the file-metadata within the current snapshot.
    - `std::set<std::filesystem::path> ListAll(bool useRecursion=true) const` — Get a list of all filesystem objects within the current snapshot.
    - `std::set<std::filesystem::path> ListOthers(bool useRecursion=true) const`
    - `std::set<std::filesystem::path> ListUnreadable(bool useRecursion=true) const` — Get a list of the objects which could not be inspected within the current snapshot (see Unreadable)
    - `std::set<std::filesystem::path> ListDirs(bool useRecursion=true) const` — Get a list of all directories within the current snapshot.
    - `std::set<std::filesystem::path> MatchFiles(std::regex matchPattern) const` — Get a list of files matching the specified regex pattern.
    - `template<class T> requires std::convertible_to<T, std::string> std::set<std::filesystem::path> MatchFiles(T matchPattern) const` — Get a list of files matching the specified regex pattern.
    - `auto operator<=>(const Directory &test) const` — Spaceship operator which defines the ordering of Directory objects via their internal path.

#### `JSL/IO/FileWriters.h`
Namespace: `JSL::IO`

- `void initialise(const std::filesystem::path &filename)` — Creates a blank file at the specified location, overwriting any other file at the given location
- `std::ofstream openStream(const std::filesystem::path &filename, std::ios_base::openmode mode=std::ios::out)` — A basic wrapper around the ofstream constructor that performs a check to ensure that the file is opened.
- `void writeString(const std::filesystem::path &filename, std::string_view content, std::ios_base::openmode mode=std::ios::out)` — Opens the provided file and writes the provided string to the file, before closing it.

#### `JSL/IO/Filesystem.h`
Namespace: `JSL::IO`

- struct `JSL::IO::report` — An inverted form of the std::optional<std::string> used to indicate if an operation was successful.
    - `bool Successful` — Indicates the operation worked.
    - `std::string Message` — If Successful is false, this contains the error message.
    - `operator bool() const` — An explicit boolean cast, allowing the report to be queried for success.
    - `operator std::string() const` — An implicit cast for converting the object into an std::string, allowing the object to be treated as a string object wherever it can.
- enum `Policy` {Strict, Generous} — The IO::Policy determines if a harmless error needs to be reported as a failure in a report (Strict), or treated as a success (Generous).
- `Policy JSL::IO::DefaultPolicy` — A global policy used by functions when one is not manually supplied.
- `report mkdir(const std::filesystem::path directory, Policy policy=DefaultPolicy)` — Attempts to create a directory at the path provided using std::filesystem::create_directories.
- `report remove(const std::filesystem::path pathToFile, Policy policy=DefaultPolicy)` — Attempts to delete the file at the path provided using std::filesystem::remove_all
- `report removeDirectory(const std::filesystem::path pathToDirectory, Policy policy=DefaultPolicy)` — Attempts to remove the object at the path.

#### `JSL/IO/ForLineIn.h`
Namespace: `JSL::IO`

- `void forLineIn(const std::filesystem::path fileName, std::function<void(std::string_view)> lineProcessor)` — Opens a textfile in read mode and iterates line-by-line, calling the callback function on each line.
- `void forLineIn(const std::filesystem::path fileName, std::function<void(std::string_view)> lineProcessor, bool &earlyStop)` — Opens a textfile in read mode and iterates line-by-line, calling the callback function on each line until the file is complete or the earlyStop flag is set to true.
- `void forSplitLineIn(const std::filesystem::path fileName, std::string_view delimiter, std::function<void(std::vector<std::string_view>)> vectorProcessor)` — Opens a textfile in read mode and iterates line-by-line, splitting the line into a vector based on a delimiter, and passing this to a callback function.
- `template<typename T> void forConvertedLineIn(const std::filesystem::path fileName, std::function<void(T)> callback)` — Reads a file into memory, and then parses them into a specified type, before applying a callback to the converted object.
- `template<class T> void forConvertedLineIn(const std::filesystem::path fileName, std::string_view delimiter, std::function<void(T)> callback)` — Reads a file into memory, and then parses them into a specified type using the provided delimiter sequence, before applying a callback to the converted object.
- `template<typename... Ts, typename Func> requires std::invocable<Func, Ts...> && (sizeof...(Ts)> 1) void forConvertedLineIn(const std::filesystem::path fileName, std::string_view delimiter, Func callback)` — Opens a textfile for reading, converts each line into a sequence of types specified by the template, and then activates a callback function with these typed arguments.

#### `JSL/IO/GetFile.h`
Namespace: `JSL::IO`

- `std::string getFile(const std::filesystem::path fileName)` — Reads a text file into memory, saving it as a raw string.
- `std::vector<std::string> getFileLines(const std::filesystem::path fileName)` — Reads a file into memory, saving each line as an element of a vector.
- `std::vector<std::string> getFileLines(const std::filesystem::path fileName, size_t nLines, bool includeBlank=true)` — Reads up to the first nLines lines of file into memory, saving each line as an element of a vector @detail The returned vector has size() < nLines if the file is shorter than nLines.
- `std::vector<std::vector<std::string>> getFileWords(const std::filesystem::path fileName, std::string_view delimiter)` — Reads a file into memory, splitting the lines into chunks determined by a delimiter.

#### `JSL/IO/Glob.h`
Namespace: `JSL::IO`

- `template<class T> requires std::convertible_to<T, std::string> std::string makeGlob(T &input)` — Converts a glob-string into a regex-string.
- `template<class T> requires std::convertible_to<T, std::string> std::regex globToRegex(T &input)` — Converts a glob-string into a regex object.
- `template<class T> requires std::convertible_to<T, std::string> std::regex multiGlobToRegex(std::vector<T> input)` — Converts a glob-string into a regex object.

#### `JSL/IO/PipedInput.h`
Namespace: `JSL::IO::Pipe`

- `bool IsPiped()` — A compile-time resolve alias for the platform specific isatty command.
- `void forLineIn(std::function<void(std::string_view)> lineProcessor)` — A similar function to forLineIn, but this one iterates through piped input (either from explit pipes "|" or from directed files "<") line by line, calling the provided function for each line This code acts sequentially, 
- `void forSplitLineIn(std::function<void(std::vector<std::string_view>)> lineProcessor, std::string_view delimiter)` — As with forLineIn, but additionally splits the line based on a delimiter This code acts sequentially, and will wait for each complete line to be passe dthrough the pipe, until it is shut down.
- `std::string save()` — Performs the most basic readin: saves the piped input to a string.

#### `JSL/IO/TemplateWriters.h`
Namespace: `JSL::IO`

- struct `JSL::IO::WriteOptions` — A POD for holding the options passed to a writing function.
    - `std::string ColumnDelimiter` — The characters used to separate elements at 'column level'.
    - `std::string RowDelimiter` — The characters used to separate elements at 'row level'.
    - `size_t Precision` — The value passed to std::setprecision to control the precision of floating point string conversions.
- `template<typename... Ts> requires ((JSL::Concept::NonStringRange<Ts> && ...) && sizeof...(Ts)> 0) void writeRows(const std::filesystem::path &filename, WriteOptions opts, const Ts &... vecs)` — Writes a container (or a series of container) to file at the specified path.
- `template<typename... Ts> requires (JSL::Concept::NonStringRange<Ts> && ...) void writeRows(const std::filesystem::path &filename, const Ts &... vecs)` — An overload of writeVector which uses the default writeoptions.
- `template<template<typename...> class Outer, JSL::Concept::NonStringRange Inner, typename... Args> void writeRows(const std::filesystem::path &filename, WriteOptions opts, const Outer<Inner, Args...> &contentMatrix)` — Writes a container-of-containers to file at the specified path.
- `template<template<typename...> class Outer, JSL::Concept::NonStringRange Inner, typename... Args> void writeRows(const std::filesystem::path &filename, const Outer<Inner, Args...> &contentMatrix)` — An overload of writeRows which uses the default write options.

#### `JSL/IO/Vault/VaultReader.h`
Namespace: `JSL::IO`

- class `JSL::IO::VaultReader` — Enables the user to stream data from a TAR-like archive on disk.
    - `VaultReader()` — Default constructor that leaves the Vault in an uninitialised state - Open() must be called to make the Vault functional.
    - `VaultReader(std::string_view filename, IO::Policy policy=Policy::Strict)` — Constructs the vault and then immediately passes the arguments to Open()
    - `void Open(std::string_view filename, IO::Policy policy=Policy::Strict)` — Initialises the vault, targeting a location which is read in as a tar-like archive.
    - `void Close()` — Shuts down the file stream.
    - `std::set<std::string> Files()` — Get the names of all the files in the archive.
    - `Stream & operator[](const std::string &file)` — Access an individual 'file' within the stream.
    - `void ForLineIn(const std::string &file, std::function<void(std::string_view)> callback)` — Perform a callback function on every line of the provided file.
    - `std::string AsText(const std::string &file)` — Copy the target file into memory as a string.
    - `std::vector<std::string> AsLines(const std::string &file)` — Copy the contents of the file into memory, storing each line as an element in a vector.
    - `template<typename... ColumnTypes, typename Func> requires std::invocable<Func, ColumnTypes...> void ForConvertedLineIn(const std::string &file, std::string_view delimiter, Func perLineFunction)` — Parse the datafile and convert each line into a tuple of datatypes based on an assumed regular tabular.
    - `template<typename... ColumnTypes> std::vector<std::tuple<ColumnTypes...>> AsTable(const std::string &file, std::string_view delimiter)` — Read the specified file into memory, whilst parsing each line into a tuple of datatypes based on an assumed regular type scheme.

#### `JSL/IO/Vault/VaultWriter.h`
Namespace: `JSL::IO`, `JSL::IO::VaultWriter`

- struct `JSL::IO::Security` — A POD for holding the standard POSIX file security data.
    - `uint32_t UID` — uid of first normal human user.
    - `uint32_t GID`
    - `std::string UName`
    - `std::string GName`
    - `uint32_t Permission` — standard linux "-rw-r--r--" permission
- class `JSL::IO::VaultWriter` — Enables the user to stream data directly into a TAR-like archive on disk.
    - `Security Settings` — The POSIX security settings assigned to all files in the vault.
    - `VaultWriter()` — Default initialiser, which places the object into an Uninitialised state.
    - `VaultWriter(std::string_view archivePath, IO::Policy policy=Policy::Strict)` — Initialises the object and immediately calls Open()
    - `void OpenVault(std::string_view path)` — Initialises the vault at the specified path
    - `Stream & NewFile(const std::string &name, bool openAsLarge=false)` — Opens a new 'file' in the archive, and associates a stream with it
    - `void Close()` — Closes the archive, and triggers the write-to-disk operation.
    - `Stream & operator[](const std::string &fileName)` — Access the stream associated with the requested file
    - `template<class T> Stream & operator<<(T msg)` — Pipe contents into the most recently accessed stream
    - `void SetPolicy(Policy policy)` — Change the Strictness policy
- class `JSL::IO::VaultWriter::Stream` — A pure virtual interface for the various types of stream, which allow streaming in of arbitrary serialisable types.
    - `bool IsLarge` — This is false unless the child type is a DirectStream, in which case it is true.
    - `template<class T> std::ostream & operator<<(const T msg)` — The streaming function; templated to allow any input type that the underlying stream can support
    - `void Export(std::string_view name, std::ofstream &file, Security &security)=0` — Ensure that the data ends up on the disk with the correct tar-formatted header.

### Log

#### `JSL/Log/Config.h`
Namespace: `JSL::Log`

- class `JSL::Log::Config` — A packager for globally accessible variables for the LoggerCore object to refer to.
    - `LogLevel Level` — The global filter level for the logs.
    - `bool AppendNewline` — If true, all Log commands have a newline automatically appended to them.
    - `bool ShowHeaders` — If true, all Log commands are preceeded by 'header info' about the type of log.
    - `bool ForceClear` — If true, LOG clears the current terminal line and resets the cursor position.
    - `size_t IndentLevel` — This value can be changed to automatically increment increment or decrement logs.
    - `size_t IndentWidth` — The number of spaces assigned per indent level (this is distinct from the tabstop size)
    - `Display::Format ErrorColour` — If Formatting active, the default colour assigned to LOG(ERROR) messages.
    - `Display::Format WarnColour` — If Formatting active, the default colour assigned to LOG(WARN) messages.
    - `Display::Format InfoColour` — If Formatting active, the default colour assigned to LOG(INFO) messages.
    - `Display::Format DebugColour` — If Formatting active, the default colour assigned to LOG(DEBUG) messages.
    - `size_t MaxIndent` — The maximum allowed IndentLevel.
    - `static Config & Global()` — A singleton for accessing the global ConfigObject used by LOG and Core to determine what messages are printed, and any associated formatting.
    - `void SetLevel(int level)` — Convenient interface for setting Level from integer values.
    - `void DisableTerminal()` — Manually disables terminal-specific code generation.
    - `void AlignSize(size_t debugReserve=20)` — Extracts the current size of the output terminal (if one exists), and computes the line-folding size.
- `Config & Global()` — An alias for JSL::Log::Config::Global that needs one less namespace indexing.

#### `JSL/Log/Core.h`

- macro `LOG(level)` — The main log interface.

#### `JSL/Log/Indent.h`
Namespace: `JSL::Log`

- class `JSL::Log::Indent` — An object that, whilst in scope, increases the overall indent level of input passed to the Logger.
    - `Indent(size_t amount=1)` — Constructs the indent-holder and increments the global counter.

#### `JSL/Log/Levels.h`
Namespace: `JSL::Log`

- enum `LogLevel` {ERROR, WARN, INFO, DEBUG, MAXLEVEL} — An encoding for different levels of logs.
- `LogLevel MakeLevel(int level)` — Convert integers to LogLevels.

### Display

#### `JSL/Display/Format.h`
Namespace: `JSL::Display`

- `std::string Reset(Element target)` — Returns the specified target back to its default state, as specified by the terminal settings.
- `std::string ResetAll()` — Returns the terminal back to its default state, as specified by the terminal settings.
- `Format Bold(bool active=true)` — Set/unset 'boldface' format (rendered as 'high colour intensity' in some terminals)
- `Format Faint(bool active=true)` — Set/unset 'low intensity' format.
- `Format Italics(bool active=true)` — Set/unset Italic typeface.
- `Format Underline(bool active=true)` — Set/unset Underline format.
- `Format Highlight(bool active=true)` — Set/unset Highlight format.
- `Format Strike(bool active=true)` — Set/unset Strikethrough format.
- `Format Black(bool targetBackgroundCol=false)` — Sets colour of foreground(background) if input is false(true).
- `Format Blue(bool targetBackgroundCol=false)` — Sets colour of foreground(background) if input is false(true).
- `Format Cyan(bool targetBackgroundCol=false)` — Sets colour of foreground(background) if input is false(true).
- `Format Green(bool targetBackgroundCol=false)` — Sets colour of foreground(background) if input is false(true).
- `Format Purple(bool targetBackgroundCol=false)` — Sets colour of foreground(background) if input is false(true).
- `Format Red(bool targetBackgroundCol=false)` — Sets colour of foreground(background) if input is false(true).
- `Format Yellow(bool targetBackgroundCol=false)` — Sets colour of foreground(background) if input is false(true).
- `Format White(bool targetBackgroundCol=false)` — Sets colour of foreground(background) if input is false(true).
- `Format DefaultColour(bool targetBackgroundCol=false)` — Set subsequent text to the default terminal colour.
- `Format Colour(uint8_t r, uint8_t g, uint8_t b, bool targetBackgroundCol=false)` — Sets the subsequent text to a colour specified by an 8-bit RGB colour code.

#### `JSL/Display/FormatClasses.h`
Namespace: `JSL::Display`

- enum `Element` {Foreground, Background, TextStyle} — Describe which element of the terminal text is being modified.
- class `JSL::Display::Format` — Wrapper around an ANSI string sequence, optimised for inserting into output streams.
    - `Format()` — Null-command constructor.
    - `Format(const std::string &input, Element kind)` — The constructor for the basic ANSI codes
    - `Format(uint8_t r, uint8_t g, uint8_t b, Element kind)` — A constructor for generating an ANSI command for 24 bit colours for either the Foreground or Background.
    - `operator std::string() const` — Casts the ANSI command to a string.
    - `bool operator==(const Format &other) const` — An equality operator that compares the internal resolved strings.
- class `JSL::Display::FormatGroup` — An aggregate container for Format objects, representing a persistent foreground/background/style composite.
    - `size_t BufferSize` — The maximum size of the StyleCarousel.
    - `void Add(const Format &cmd)` — Accumulates the command into the current format, based on the Format::type member.
    - `void Add(const FormatGroup &cmd)` — Accumulates the provided group into the current format.
    - `FormatGroup()` — Default constructor; initialised to an unstyled state.
    - `FormatGroup(const Format &a)` — Constructs a group which is default, except for the provided command.
    - `operator std::string() const` — A stringification operator, returns the aggregated ANSI commands as a pure string.
- concept `template<typename T> JSL::Display::FormatType` — Matches objects that are constructible in to a FormatGroup, or for which JSL::Format::FormatGroup::Add() works
- `template<FormatType T, FormatType U> FormatGroup operator+(const T &a, const U &b)` — Operator overload for adding together two format-like objects.
- `template<FormatType T> std::string operator+(const T &a, std::string_view &&b)` — Operator overload for compositing together string_views and format groups into a 'formatted string'.
- `template<FormatType T> std::string operator+(std::string_view &&b, const T &a)` — Operator overload for compositing together a string and a post-fixed format string.

#### `JSL/Display/ProgressBar.h`
Namespace: `JSL::Display::Progress`

- class `JSL::Display::Progress::Bar` — A dynamic progress bar which uses Terminal::ClearLine commands to erase the previous bar, and write a new one with the updated progress.
    - `Bar(size_t duration, size_t barLength=20)` — Constructor for a single-layer dynamic progress bar.
    - `Bar(std::vector<size_t> &&durations, size_t barLength=20)` — Constructor for a multi-layer dynamic progress bar.
- class `JSL::Display::Progress::Static` — A static progress bar which slowly outputs one character at a time, until the bar is full, with no deletions or cursor magic.
    - `Static(size_t length, size_t barLength=20)` — Constructor for a single-layer static progress bar.

#### `JSL/Display/Terminal.h`
Namespace: `JSL::Display`

- `typedef std::string JSL::Display::TerminalCommand` — A basic wrapper to make TerminalCommands look more fancy than simple strings, and to remind users that the result of treating them as strings is non-trivial (i.e.
- `const TerminalCommand JSL::Display::HideCursor` — Hides the cursor.
- `const TerminalCommand JSL::Display::ShowCursor` — Shows the cursor.
- `const TerminalCommand JSL::Display::CursorUp` — Moves the cursor up one line.
- `const TerminalCommand JSL::Display::Backspace` — Deletes the previous character (except newlines)
- `const TerminalCommand JSL::Display::EraseAllRight` — Erases all characters to the right of the cursor position.
- `const TerminalCommand JSL::Display::EraseAllLeft` — Erases all characters to the left of the cursor position.
- `const TerminalCommand JSL::Display::ClearLine` — Clears the entire line (but does not move the cursor position)
- `const TerminalCommand JSL::Display::ClearScreen` — Clears the entire terminal (and scrollback buffer)
- `const TerminalCommand JSL::Display::ResetPosition` — Moves the cursor to position (1,1) (the top left of the screen)
- enum `Direction` {Up, Down, Right, Left} — Specify the direction of terminal movement.
- `TerminalCommand Move(Direction dir, unsigned int steps)` — Move the cursor a specified number of steps in a given direction.
- `TerminalCommand MoveToColumn(uint32_t column)` — Moves the cursor to the specified column in the current line (no other text is affected)
- class `JSL::Display::GlobalEnvironment` — A class representing the current state of the terminal.
    - `bool DynamicUpdates` — If true, Rows() and Columns() auto-update every time they are queried.
    - `size_t Rows()` — The number of vertical lines in the current terminal (without scrolling)
    - `size_t Columns()` — The number of horizontal characters per line in the current terminal.
    - `size_t TabSize()` — The size of a tab block used by the current application.
    - `void SetTabSize(size_t newtab)` — Allows the user to specify the tabsize that should be used for any parsed string @important This does not alter the size of raw tabs sent to std::cout; only those processed by LOG and other JSL string manipulators.
    - `void CacheSize()` — Uses ioctl to query the current dimensions of the terminal, and cache them for future retrieval.
    - `void CacheANSI()` — Determine if the output stream can interpret ANSI escape sequences.
    - `bool IsANSICapable()` — Query the cached value to determine if the output stream can interpret ANSI escape sequences.
- `GlobalEnvironment & Terminal()` — Access the global terminal environment state.

### Interface

#### `JSL/Interface/Aggregator.h`
Namespace: `JSL::Interface`

- concept `template<typename T> JSL::Interface::HasFieldList` — Detects if an Aggregator has been correctly assigned a FieldList member.
- class `template<class Derived> JSL::Interface::Aggregator` — A CRTP class for turning a POD into a fully configurable entity using the ConfigurableCommandLine protocol.
    - `std::string Name` — The name given to this settings block when displayed on the Help Menu.
    - `std::vector< std::string > Commands` — A list of Commands parsed by the CommandLine.
    - `HelpMetaData HelpData` — Metadata associated with the visual display when in the Help Menu.
    - `std::vector<std::string> & Parse(int argc, char **argv)` — The 'activation function' which reads from the program input and any config files, and hten automatically parses the output into the typed member variables
    - `void DefaultInitialise()` — An alias for 'Reset' that indicates that it also does the initialisation.
    - `void Configure(std::filesystem::path file, std::string delim)` — The 'activation function' which reads from the program input and any config files, and hten automatically parses the output into the typed member variables
    - `void Configure(std::vector<std::string> fileLines, std::string delim)`
    - `void Reset()` — Resets all member variables to their default value.
    - `std::optional<std::string> GetString(std::string key)` — Searches for a value matching the key, and if present, returns the string representation of its current value
    - `void Help(bool isConsole=false)` — Displays a detailed help message including documentation for all member variables
    - `void Export(std::filesystem::path target, bool excludeDefaults=false)` — Constructs a config file which can reconstruct the current state of the aggregator
    - `std::string ExportAsString(bool excludeDefaults=false)` — Creates a string equal to the contents of the equivalent config file
    - `ContextMap GetContext()` — Gets a copy of the current key-context

#### `JSL/Interface/CommandLine.h`
Namespace: `JSL::Interface`

- class `JSL::Interface::CommandLine` — A class for tokenising and organising argv array parsed into the system.
    - `std::vector< std::string > Commands` — The ' commands' which are usually used to indicate high-level changes in behaviour of the code.
    - `std::map< std::string, std::string > UnparsedArguments`
    - `CommandLine(int argc, char **argv, ContextMap context={})` — Constructs and parses the command line object at initialisation The context and alias arguments are used to construct a Interface::KeyMapper object, which determines the correct way to assign tokens; this results in a mu
    - `CommandLine(ContextMap context)` — Delayed initialisation; no parsing is called.
    - `void Parse(int argc, char **argv)` — Executes the parsing routine on the input data
    - `template<class T> T Parse(std::string id, T defaultValue)` — Perform the type-conversion from the cached string argument into the required output format.
    - `template<class T> T Parse(const std::vector<std::string> &ids, T defaultValue)` — Perform the type-conversion from the cached string argument into the required output format.
- class `JSL::Interface::ConfigurableCommandLine` — A union of the CommandLine and Config object
    - `ConfigurableCommandLine(int argc, char **argv, ContextMap context={})` — The smart initialiser The context and alias arguments are used to construct a Interface::KeyMapper object, which determines the correct way to assign tokens; this results in a much more powerful and consistent interface.

#### `JSL/Interface/Config.h`
Namespace: `JSL::Interface`

- class `JSL::Interface::Config` — A class which parses config files & stores the data in a similar fashion to the CommandLine arguments.
    - `Config(std::vector<std::string> contents, std::string_view configDelim, ContextMap &keys)` — Initialises a Config file reading from a series of strings
    - `Config(std::filesystem::path path, std::string_view configDelim, ContextMap &keys)` — Initialises a Config file reading from the target file
    - `Config(std::vector<std::filesystem::path> paths, std::string_view configDelim, ContextMap &keys)` — Initialises a Config file reading sequentually from the target files
    - `Config(std::string pathlist, std::string_view configDelim, ContextMap &keys)` — Initialises a Config file reading sequentually from the target files, which are assumed to be stored as a space-delimted array inside the string
    - `template<class T> T Parse(std::string id, T defaultValue)` — Perform the type-conversion from the cached string argument into the required output format.
    - `template<class T> T Parse(const std::vector<std::string> &ids, T defaultValue)` — Perform the type-conversion from the cached string argument into the required output format.
    - `std::map< std::string, std::string > UnparsedArguments`

#### `JSL/Interface/Console.h`
Namespace: `JSL::Interface`, `JSL::Interface::ConsoleHelper`

- struct `JSL::Interface::ConsoleHelper` — A non-templated helper object used for the Console routine.
    - `bool ShowIntro` — If true, a syntax description is placed at the beginning of the Console routine.
    - `JSL::Display::Format CmdColor` — The colour applied to 'example commands', and to the user input.
    - `std::string ExitString` — The string which will be used as the exit command.
    - `std::string SetString` — The string which will be used as the key-overwrite command.
    - `std::string AddString` — The string which will be used as the vector-add command.
    - `std::string RemoveString` — The string which will be used as the vector-remove command.
    - `std::string ShowString` — The string which will be used as the show-value command.
    - `std::string HelpString` — The string which will be used as the show-help command.
    - `std::string ConsoleString` — The string which is inserted before each input line.
    - `std::string UnrecognisedCommand` — The string output when the user enters a non-blank command other that set, show etc.
    - `bool caseInsensitive` — If true, the commands are case-insensitive.
    - `void LoopPrompt()` — Prints ">> " + modifies the colour at the start of each command prompt.
    - `void InitialPrompt()` — If ShowIntro is true, prints the syntax menu to screen.
    - `void Warn(std::string_view string)` — A wrapper for LOG(WARN) to avoid linking header files too tightly
    - `void Print(std::string_view string)` — A function which prints using the LOG(INFO) syntax, but avoids the conditional check, so prints at any logging level @detail This is to be used for info-like statements that the user asked for, and so shouldn't be hidden
    - `void Unformat()`
    - `CmdTokens Tokenise(std::string command, ContextMap context)` — Parses a user provided command, and tokenises it
    - `std::pair<std::string, std::string> VectorExtract(std::string input)`
    - `std::string ConstructReducedVector(std::string original, std::string element)`
- struct `JSL::Interface::ConsoleHelper::CmdTokens` — A POD for holding the tokenisation information.
    - `bool ExitCommand` — Set to true when the input command is equal to ExitString.
    - `std::string Command` — The extracted Command, which must match SetString, ShowString etc.
    - `std::string Argument` — The argument to be passed on.
- `template<class T> requires std::derived_from<T, Aggregator<T>> && HasFieldList<T> T Console(T aggregator, ConsoleHelper helper={})` — Initialises a (blocking) user interface which allows the user to modify or view variables in the selected Aggregator using the same syntax as in a config file.

#### `JSL/Interface/Context.h`
Namespace: `JSL::Interface`

- class `JSL::Interface::Context` — The metadata associated with a configurable command value.
    - `KeyType ParseType` — The expected key type; indicating how tokens should be consumed and distributed.
    - `std::vector< std::string > Aliases` — Any names (including the canonical name) which can be used to refer to the parameter.
    - `bool ResetState` — Becomes true if the parameter recieved a reset signal during parsing; used for correctly back-integrating config files.
    - `Context(std::vector<std::string> aliases, KeyType type=KeyType::Value)` — Constructor for an individual context
    - `Context(std::initializer_list<std::string> aliases, KeyType type=KeyType::Value)` — Constructor for an individual context
- class `JSL::Interface::ContextMap` — An aggregate map of all the metadata that a given CommandLine/Config may use; allowing for the throwing of errors if an unknown value is passed to it.
    - `bool Initialised`
    - `ContextMap(std::vector<Context> context={})` — Creates a context map from the input data If no context is provided, enters 'dumb' mode, where no validation occurs
    - `ContextMap(std::initializer_list<Context> context)` — Creates a context map from the input data If no context is provided, enters 'dumb' mode, where no validation occurs
    - `std::pair<std::string, KeyType> GetCanonical(const std::string &key)` — Get the 'canonical name' and parse type of the provided alias.
    - `bool Contains(const std::string &key)` — Detects if a key is a valid alias.
    - `std::vector<std::string> GetClusteredKeys(const std::string &key)`
    - `void SetReset(const std::string &key)` — Sets the ResetState flag for the associated alias to true
    - `bool GetReset(const std::string &key)` — Gets the ResetState flag for the associated alias
    - `void AddContext(Context input)`

#### `JSL/Interface/Field.h`
Namespace: `JSL::Interface`

- class `template<typename T> JSL::Interface::Field` — Used to declare entries in an Aggregator object's FieldList member; connected the input value to the metadata about it.
    - `T & Value` — A reference to the external value connected to this field.
    - `std::string Name` — The display name of the field.
    - `std::vector< std::string > Aliases` — A list of aliases, to be assigned to this field's Context.
    - `T Default` — The default value to be assigned to the Value if the Parser did not recieve an override.
    - `std::string Help` — The message to be displayed when Help mode is activated; documentation as to the purpose and role of this field within the code.
    - `Field(T &value, std::string name, std::vector<std::string> aliases, T def, std::string help)` — Basic constructor.
- concept `template<typename T> JSL::Interface::IsField`
- macro `JSL_Field(variable, aliases, default, documentation)` — Constructs a JSL::Interface::Field object where the name field is populated automatically at compile time by the stringified variable name.

#### `JSL/Interface/Help.h`
Namespace: `JSL::Interface`

- class `JSL::Interface::HelpMetaData` — A set of strings used to configure the contents of the Help Message.
    - `std::string UsageString` — The string which immediately follows "./program" when the usage is declared.
    - `std::string UsageSubstring` — A string which appears (if ASCI active) in greyed out text beneath the UsageString declaration.
    - `std::string ProgramName` — The 'title' of the program, entered in a summary section.
    - `std::string ProgramDescription` — The text which is entered into the summary section after the title
    - `std::map< std::string, std::string > Commands` — A list of commands or positional arguments accepted by the code, and a description of what they do.

#### `JSL/Interface/KeyTypes.h`
Namespace: `JSL::Interface`

- enum class `KeyType` {Value, Flag, Multivalue, String} — Enum for dictating the different contexts a parameter value might have; distinguished by how they interact with pre-existing values and differing keys.
- struct `template<typename T> JSL::Interface::MapTypeToKey` — Template function to convert general types to KeyType::Value.
    - `static constexpr KeyType value`
- struct `template<> JSL::Interface::MapTypeToKey< bool >` — Template function to convert boolean types to KeyType::Flag.
    - `static constexpr KeyType value`
- struct `template<> JSL::Interface::MapTypeToKey< std::string >` — Template function to convert string types to KeyType::String.
    - `static constexpr KeyType value`
- struct `template<JSL::Concept::NonStringRange T> JSL::Interface::MapTypeToKey< T >` — Template function to convert container types to KeyType::Multivalue.
    - `static constexpr KeyType value`
- `template<typename T> KeyType InferKeyType(T value)`

#### `JSL/Interface/ParserBase.h`
Namespace: `JSL::Interface`

- class `JSL::Interface::ParserBase`
    - `std::map< std::string, std::string > UnparsedArguments`
    - `ParserBase(ContextMap keys)`
    - `template<class T> T Parse(std::string id, T defaultValue)` — Perform the type-conversion from the cached string argument into the required output format.
    - `template<class T> T Parse(const std::vector<std::string> &ids, T defaultValue)` — Perform the type-conversion from the cached string argument into the required output format.

### Time

#### `JSL/Time/TimeFormatter.h`
Namespace: `JSL::Time`

- `std::string FormatDuration(double timeInSeconds)` — Convert a duration in seconds into a formatted string.
- `std::string FormatDuration(std::chrono::time_point<std::chrono::system_clock> start, std::chrono::time_point<std::chrono::system_clock> end)` — Convert the difference between two time points into a formatted string.

#### `JSL/Time/Timer.h`
Namespace: `JSL::Time`

- class `JSL::Time::Timer` — A class for measuring the duration between two function calls.
    - `Timer()` — Initialises a new Timer obejct in a default state (awaiting a Start() command)
    - `void Start()` — Record the current time as start, and mark the timer as running.
    - `void Stop()` — Records the current time as end.
    - `double Measure()` — Return the time (in seconds) between the stop time and the start time.
    - `double Lap()` — Peek at the current value of the timer, without stopping it.
    - `std::string Display()` — Equal to FormatDuration(Measure())

### Async

#### `JSL/Async/ParallelPool.h`
Namespace: `JSL::Async`

- enum class `DistributionPolicy` {Sequential, Balanced} — Determine how tasks are assigned to workers during a tight Pool::LoopTask.
- concept `template<typename T> JSL::Async::VectorStorable`
- class `JSL::Async::Pool` — Spins up a bunch of workers which wait for new asynchronous tasks to be given to them.
    - `Pool(size_t ncores)` — Construct a parallel pool with a number of worker threads spun up, awaiting tasks.
    - `void AsyncTask(std::function<void()> func)` — Adds the task into a queue to be executed by asynchronous threads.
    - `template<class T> std::future<T> AsyncReturn(std::function<T()> func)` — Adds the task into a queue to be executed by asynchronous threads, and returns a promise of the return value.
    - `void LoopTask(size_t nLoop, std::function<void(size_t)> func, DistributionPolicy policy=DistributionPolicy::Sequential)` — Executes a set number of copies of the task.
    - `template<VectorStorable T> std::vector<T> LoopReturn(size_t nLoop, std::function<T(size_t)> func, DistributionPolicy policy=DistributionPolicy::Sequential)` — Executes a set number of copies of the task, and stores the return values in an output vector.
    - `template<VectorStorable T> void LoopReturn(std::vector<T> &holder, std::function<T(size_t)> func, DistributionPolicy policy=DistributionPolicy::Sequential)` — Executes a set number of copies of the task, and stores the return values in a vector provided by the user.
    - `void Synchronise()` — Blocks until all tasks in the queue have been completed.
    - `Pool(const Pool &)=delete` — Deleted copy constructor (threads are non copyable)
    - `Pool(Pool &&)=delete` — Deleted move constructor (threads are non moveable)

#### `JSL/Async/Socket/Broadcaster.h`
Namespace: `JSL::Async::Socket`

- class `JSL::Async::Socket::Broadcaster` — Sends (stringified) messages to its paired socket.
    - `Broadcaster()` — A blank constructor, placing the object into an uninitialised state.
    - `Broadcaster(std::string_view socketName)` — Constructs a Broadcaster object and attempts to pair it with the socket matching the input name.
    - `void SetTarget(std::string_view socketName)` — Attempts to create a connection to a socket with matching identifier.
    - `bool Transmit(std::string_view message)` — Places the message into the queue associated with the target socket.

#### `JSL/Async/Socket/CrossPlatformHeaders.h`

- macro `POSIXMODE`
- macro `INVALID_SOCKET_VAL`
- macro `CLOSE`
- macro `CONNECTION_REFUSED`

#### `JSL/Async/Socket/Listener.h`
Namespace: `JSL::Async::Socket`

- enum class `ReadStatus` {Success, TimedOut, ConnectionClosed, MessageTooLong, Error} — An enum used to describe the status of a returned message from the Listener.
- struct `JSL::Async::Socket::MessageResult` — Holds the result of a Read() call to the Listener.
    - `ReadStatus Status` — If this is ReadStatus::Success, then the message can be read, otherwise Message will be blank.
    - `std::string Message` — The string transmitted to the socket.
- class `JSL::Async::Socket::Listener`
    - `using JSL::Async::Socket::Listener::milliseconds = std::chrono::milliseconds` — Just to avoid really long function signatures.
    - `Listener()` — A blank constructor that places the object in an uninitialised state.
    - `Listener(std::string_view socketName, bool forceAcquire=false, milliseconds gracePeriod=milliseconds(50))` — A constructor which initialises the object (equivalent to a = Listener(); a.Initialise(..)) After this is called, no other sockets with the same identifier can be created until Close() is called.
    - `void Initialise(std::string_view socketName, bool forceAcquire=false, milliseconds gracePeriod=milliseconds(50))` — (Re)initialise a socket with the given identifier.
    - `MessageResult Read(milliseconds timeout=milliseconds(50))` — A blocking call which waits for a message to arrive.
    - `void Close()` — Closes the file descriptors and removes the socketfile, releasing it for the next user.
    - `void SetMaximumPayload(size_t size)` — Sets the number of bytes (~= number of characters) a message can contain before a ReadStatus::MessageTooLong error is issued

#### `JSL/Async/Socket/Transmit.h`
Namespace: `JSL::Async::Socket`

- `bool Transmit(std::string_view targetSocket, std::string_view msg)` — Sends a message to a Socket with matching identifier.

#### `JSL/Async/Watcher/FileWatcher.h`
Namespace: `JSL::Async::Watcher`

- macro `LINUXMODE`
- enum class `ChangeType` {Create, Delete, Modify} — Describes the change that was applied to an object.
- enum class `ObjectType` {File, Directory, Other} — Describes the type of object that has been modified.
- struct `JSL::Async::Watcher::FileChange` — Describes a change to a single filesystem unit.
    - `std::filesystem::path Path` — The path to the object (relative to the RootPath of the Watcher)
    - `ChangeType Change` — The type of change which occurred (renames are counted as a sequential delete-then-create)
    - `ObjectType Object` — The type of object.
    - `auto operator<=>(const FileChange &other) const` — Defines an ordering based on the path, so that we can put this object in a set.
- class `JSL::Async::Watcher::File` — An Async::Watcher class that fires a callback function whenever a file or directory is changed.
    - `using JSL::Async::Watcher::File::callback = std::function<void(std::set<FileChange>)>`
    - `File()` — Blank constructor: creates an object in an uninitialised state.
    - `File(std::filesystem::path path, bool recursive, callback fcn)` — Creates a Watcher which calls the provided function on batches of files which are changed.
    - `void Initialise(std::filesystem::path path, bool recursive, callback fcn)` — A delayed initialisation (for blank-constructed watchers), or sets a new callback function.
    - `void AddWhiteList(std::string whiteGlob)` — Adds in a new pattern to the whitelist.
    - `void AddBlackList(std::string blackGlob)` — Adds in a new pattern to the blacklist.
    - `void Start()` — A non-blocking function call which starts the process of watching cin.
    - `void Stop()` — Stops the parallel thread and joins it, halting any further callbacks.
    - `void SetDebounceTime(size_t milliseconds)`

#### `JSL/Async/Watcher/InputWatcher.h`
Namespace: `JSL::Async::Watcher`

- class `JSL::Async::Watcher::Input` — An Async::Watcher class that fires a callback function whenever a complete line is entered into the standard input.
    - `using JSL::Async::Watcher::Input::callback = std::function<void(std::string)>`
    - `Input()` — Blank constructor: creates an object in an uninitialised state.
    - `Input(callback fcn)` — Creates a Watcher which calls the provided function on every complete line passed to the standard input.
    - `void Initialise(callback fcn)` — A delayed initialisation (for blank-constructed watchers), or sets a new callback function.
    - `void Start()` — A non-blocking function call which starts the process of watching cin.
    - `void Stop()` — Stops the parallel thread and joins it, halting any further callbacks.
    - `Input(const Input &)=delete` — Deleted for rule-of-3.

#### `JSL/Async/Watcher/Panopticon.h`
Namespace: `JSL::Async::Watcher`

- class `JSL::Async::Watcher::Panopticon` — The All-Seer; a manager class for multiple Async::Watcher objects, acting as a central orchestrator for a multi-input system.
    - `using JSL::Async::Watcher::Panopticon::strCallBack = std::function<void(std::string)>` — callbacks which take a single string argument (for CIN or SOCKET instructions)
    - `using JSL::Async::Watcher::Panopticon::batchCallBack = std::function<void(std::set<FileChange>)>` — callbacks which take a whole batch of files (for FILE instructions)
    - `using JSL::Async::Watcher::Panopticon::fileCallBack = std::function<void(FileChange)>` — callbacks which take a single file change (for FILE instructions)
    - `void SetInputCallback(strCallBack fcn, std::optional<std::string> exitString=std::nullopt, bool overwriteExisting=false)` — Activates the Watcher::Input module, and assigns the callback function to process any data passed to cin.
    - `void SetSocketCallback(std::string socketID, strCallBack fcn, bool forceAcquire=false, bool overwriteExisting=false)` — Activates the Watcher::Socket module, and assigns the callback function to process any data passed to the named socket.
    - `void SetFileBatchCallback(std::string watchedDirectory, bool recursive, batchCallBack fcn, bool overwriteExisting=false)` — Activates the Watcher::File module, and assigns the callback function to process the full batch of files passed to the named directory.
    - `void SetFileBatchCallback(std::filesystem::path watchedDirectory, bool recursive, batchCallBack fcn, bool overwriteExisting=false)` — Activates the Watcher::File module, and assigns the callback function to process the full batch of files passed to the named directory.
    - `void SetSingleFileCallback(std::string watchedDirectory, bool recursive, fileCallBack fcn, bool overwriteExisting=false)` — An alternative to the SetFileBatchCallback, where the callback function is per-file, rather than for the whole batch.
    - `void SetSingleFileCallback(std::filesystem::path watchedDirectory, bool recursive, fileCallBack fcn, bool overwriteExisting=false)` — An alternative to the SetFileBatchCallback, where the callback function is per-file, rather than for the whole batch.
    - `void Start()` — A blocking function which activates all initialised Watchers, and executes any tasks placed into the queue.
    - `void Stop()` — Sends a SHUTDOWN instruction to the queue, before causing the Start() loop to exit.
    - `void PauseInput()` — Stops the Watcher::Input reading the standard input, until ResumeInput() is called.
    - `void ResumeInput()` — Lets the Watcher::Input read the standard input again, after PauseInput()
    - `void SetDebounceTime(size_t milliseconds)` — Sets the debounce scale for all file watchers @ param milliseconds The debounce time.

#### `JSL/Async/Watcher/SocketWatcher.h`
Namespace: `JSL::Async::Watcher`

- class `JSL::Async::Watcher::Socket` — An Async::Watcher class that fires a callback function whenever a message is recieved to the watched Socket.
    - `using JSL::Async::Watcher::Socket::callback = std::function<void(std::string)>`
    - `Socket()` — Blank constructor: creates an object in an uninitialised state.
    - `Socket(std::string_view socketName, callback fcn, bool forceAcquire=false)` — Creates a Watcher which calls the provided function on data recieved by the named socket.
    - `void Initialise(std::string_view socketName, callback fcn, bool forceAcquire=false)` — A delayed initialisation (for blank-constructed watchers), or sets a new callback function.
    - `void Start()` — A non-blocking function call which starts the process of watching cin.
    - `void Stop()` — Stops the parallel thread and joins it, halting any further callbacks.
    - `void SetTimeout(std::chrono::milliseconds time)` — Sets the value of the Listener timeout duration

### Concepts

#### `JSL/Concepts/numerics.h`
Namespace: `JSL::Concept`

- concept `template<typename T> JSL::Concept::Integer` — Any integral type (excluding bools, or chars and extensions thereof)
- concept `template<typename T> JSL::Concept::Numeric` — Any primitive numeric type (excluding bools, or chars and extensions thereof)
- concept `template<typename T> JSL::Concept::DurationLike` — Matches any type that can be converted into a chrono::duration.

#### `JSL/Concepts/optional.h`
Namespace: `JSL::Concept`

- concept `template<typename T> JSL::Concept::OptionalLike` — A Concept which matches with any std::optional<T>

#### `JSL/Concepts/pointers.h`
Namespace: `JSL::Concept`

- concept `template<typename T> JSL::Concept::UniquePtr` — Matches all types which are wrapped in a unique pointer.
- concept `template<typename T> JSL::Concept::SharedPtr` — Matches all types which are wrapped in a shared pointer.
- concept `template<typename T> JSL::Concept::SmartPtr` — Matches all types which are either a shared_poiter or a unique_pointer.

#### `JSL/Concepts/ranges.h`
Namespace: `JSL::Concept`

- `using JSL::Concept::RangeInternalType = typedef std::iter_value_t<decltype(std::begin(std::declval<T &>()))>` — A concept which extracts the 'internal type' of range-like objects; useful for writing template functions which accept arbitrary ranges as inputs.
- concept `template<typename T> JSL::Concept::Iterable` — A concept matching types which support basic iteration
- concept `template<typename T> JSL::Concept::SearchableRange` — A concept which defines objects that can be iterated through, and has a 'size' member.
- concept `template<typename T> JSL::Concept::IndexableRange` — A concept which mataches any SearchableRange which can also be indexed using [] notation.
- concept `template<typename T> JSL::Concept::NonStringRange` — A concept which matches any iterable range, but which is not an std::string (or related subtypes)

#### `JSL/Concepts/strings.h`
Namespace: `JSL::Concept`

- concept `template<typename T> JSL::Concept::StringLike` — A concept that matches any string, and the associated subtypes (char *, std::string_view, and so on)

#### `JSL/Concepts/tuple.h`
Namespace: `JSL::Concept`

- concept `template<typename T> JSL::Concept::TupleLike` — A template concept which matches to both std::tuple and std::pair, and anything else with a similar interface.

### (top level)

#### `JSL.h`

- macro `JSL_ACTIVE`
