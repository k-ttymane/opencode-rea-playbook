# Managed and virtual-machine artifacts

- Distinguish actual bytecode/metadata from native hosts, mixed-mode code, AOT output and bundles. Fingerprint runtime and version from headers and metadata, not file extension.
- .NET: inspect CLR header, assemblies, types, methods, metadata tokens, IL, references and resources. Resolve delegates, virtual dispatch and reflection where evidence permits. Distinguish managed IL from ReadyToRun/native AOT and native dependencies.
- JVM/Android: inspect class files, JAR/APK/DEX manifests, bytecode, resources, component entry points and native JNI libraries. Identify obfuscation, generated code and reflection; track call paths across native boundaries.
- WebAssembly: inspect module sections, imports/exports, function indices, tables, memory and host bindings. Do not equate a function index with a file offset or machine address.
- Select a compatible installed tool (e.g. ILSpy, javap, JADX, a Wasm disassembler) rather than assuming a native decompiler is sufficient. Do not claim recovery of original source, comments or symbols that metadata does not preserve.
