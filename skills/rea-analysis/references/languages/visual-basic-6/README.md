# Optional language module: classic Visual Basic 6

## Native vs P-code
A dependency on MSVBVM60.DLL suggests VB6, but does not distinguish native compilation from P-code. Inspect entry behavior, VB object metadata, method bodies and actual x86 instructions. CLR absence only excludes ordinary CLR metadata; it does not prove native VB6. Do not misidentify installer dependencies as application dependencies.

## Coordinates and API calls
Use only for a target with evidence of classic VB6. Generic PE analysis is covered in `../../platforms/native.md`.
For PE, RVA = VA - image base (use the relevant loaded/preferred base). File offset is section-mapped and need not equal RVA. Use `pefile` or a verified PE mapper, validate mapped bytes and section characteristics, and label all three. An instruction address referencing a string is not necessarily a procedure entry. A string itself is not code.

VB6 external API declarations may be resolved by the runtime instead of appearing in the PE import table. The included `pe_trace.py` scans one observed x86 thunk pattern and direct relative CALL/JMP candidates, plus address mappings and runtime import jump stubs. It is not a VB6 parser or disassembler. Confirm descriptors, instruction boundaries and control flow independently. A zero match is not proof an API is unused. Investigate object metadata, vtables, indirect calls and other thunk variants.

## Timing and rendering
- `WH_MOUSE` = 7; `WH_KEYBOARD` = 2; `WH_MOUSE_LL` = 14; `WH_KEYBOARD_LL` = 13. Verify constants, return semantics and structure layouts against SDK definitions.
- `WM_MOUSEMOVE` = 0x0200; `WM_NCMOUSEMOVE` = 0x00A0. Mouse-message suppression masks are not inherently timing thresholds. Trace their actual bit tests and return paths.
- `SetTimer` clamps intervals below 10 ms; `WM_TIMER` is low priority. A requested 144 Hz interval (about 6.94 ms) is not proof of delivered cadence. Traditional 15.625 ms timer granularity is not a universal hardware ceiling. `GetTickCount` is not a high-resolution clock; `QueryPerformanceCounter` measures time but does not itself schedule work.
- VB6 intrinsic Timer controls may rely on the runtime rather than a directly declared Windows API. Examine form/control metadata, event handlers, Interval and Enabled assignments, and configuration-dependent branches.
- Distinguish hook notifications, cursor polling, position updates, redraws, and displayed frames. Separate transparent window movement from repaint. Async messages carrying shared state may skip intermediate coordinates; do not assert a fixed rate without evidence.
- Proposed high-resolution scheduling must preserve UI thread affinity, handle reentrancy and teardown, avoid busy waiting, and keep animation time independent of render frequency. Runtime measurement is required to prove the visual result.

References: [SetTimer](https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-settimer), [WM_TIMER](https://learn.microsoft.com/en-us/windows/win32/winmsg/wm-timer), [GetTickCount](https://learn.microsoft.com/en-us/windows/win32/api/sysinfoapi/nf-sysinfoapi-gettickcount), [SetWindowsHookExA](https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-setwindowshookexa), [PE format](https://learn.microsoft.com/en-us/windows/win32/debug/pe-format).
