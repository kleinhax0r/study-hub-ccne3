# Code Starter (C / C++ / C#)

Everything is preconfigured for VS Code. Open this folder in VS Code:
`File > Open Folder > code-starter`

## Toolchain
- C / C++: MinGW-w64 GCC 16.2 at `C:\msys64\ucrt64\bin` (already on your PATH)
- Debugger: GDB 18.1
- C#: .NET SDK 10 (`dotnet`)
- CMake 4.4 (optional, for larger projects)

## Run from the terminal
```powershell
# C
cd c; gcc -g -Wall hello.c -o hello.exe; .\hello.exe

# C++
cd cpp; g++ -g -Wall -std=c++17 hello.cpp -o hello.exe; .\hello.exe

# C#
cd csharp; dotnet run
```

## Run / debug from VS Code
- `Ctrl+Shift+B` -> pick **C: build**, **C++: build**, or **C#: build**
- `F5` -> pick **C: debug**, **C++: debug**, or **C#: debug**

## Notes
- If IntelliSense complains, reload the window (`Ctrl+Shift+P` -> "Developer: Reload Window").
- New C# project: `dotnet new console -o MyApp` then `cd MyApp; dotnet run`
