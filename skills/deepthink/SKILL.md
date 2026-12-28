---
name: deepthink
description: Ask a local, offline Ollama model (default deepseek-r1:14b) a question for a second opinion, log the exchange to .deepseek/convos/ in the current project, and critically weigh the reply. Use when the user asks to "deepthink" something, wants a second opinion from a local model, wants to stress-test math or reasoning privately and offline, or explicitly invokes /deepthink.
---

# deepthink

Ask a local model running through Ollama, on this machine, offline. Nothing
in the question or the reply is sent anywhere. That is the entire reason a
local model may be used at all for material that must stay private. Never
substitute a hosted model for this skill; the offline guarantee is the point.

## Before first use

Confirm Ollama is installed and the model is pulled:

```
ollama list
```

If the target model is missing, pull it first (`ollama pull deepseek-r1:14b`
or whichever model the user names). Do not silently substitute a different
one.

The script below is PowerShell, for Windows, where it stops a model that has gone quiet. On Mac or Linux, run `ollama run <model> "<question>" > <log> 2>&1` in
the background and watch the log the same way.

## Steps

1. **Get the question.** If none was given, ask what to ask rather than
   guessing one.

2. **Run it backgrounded, with an idle timeout, not a total-time cap.**
   Reasoning models can legitimately run long; only close the process after
   a stretch of *no new output*, never on total elapsed time alone. Default
   idle window: 10 minutes. Ask the user if they want a different one.

   Use `Start-Process`, not `Start-Job`: a job does not inherit the working
   directory, so a relative log path silently resolves to the wrong folder
   and the response vanishes with no visible error. Redirect stdout to a
   temp file directly:

   ```powershell
   $repoRoot = (Get-Location).Path
   $log = Join-Path $repoRoot ".deepseek\convos\deepthink-$(Get-Date -Format yyyyMMdd-HHmmss).md"
   $tmpLog = $log + '.tmp'
   $errLog = $log + '.err'
   $q = "<the question>"

   "## Q: $q`n" | Out-File -FilePath $log -Encoding utf8

   $proc = Start-Process -FilePath "ollama" -ArgumentList @('run', '<model>', $q) `
     -RedirectStandardOutput $tmpLog -RedirectStandardError $errLog `
     -WorkingDirectory $repoRoot -NoNewWindow -PassThru

   $idleLimitSec = 600   # 10 minutes; adjust if asked
   $pollSec = 10
   $lastSize = -1
   $idleSec = 0
   $timedOut = $false

   while (-not $proc.HasExited) {
     Start-Sleep -Seconds $pollSec
     $size = 0
     if (Test-Path $tmpLog) { $size = (Get-Item $tmpLog).Length }
     if ($size -gt $lastSize) { $idleSec = 0; $lastSize = $size } else { $idleSec += $pollSec }
     if ($idleSec -ge $idleLimitSec) {
       $timedOut = $true
       Stop-Process -Id $proc.Id -Force -ErrorAction SilentlyContinue
       break
     }
   }

   if (Test-Path $tmpLog) {
     Get-Content $tmpLog | Out-File -Append -FilePath $log -Encoding utf8
   }
   # Do NOT Remove-Item the temp file: in at least one sandboxed environment
   # this triggered a spurious "protected path" block unrelated to the
   # actual path content. Leaving the .tmp file behind costs nothing.
   if ($timedOut) {
     "`n(TIMED OUT -- no new output within the idle window, process closed)" | Out-File -Append -FilePath $log -Encoding utf8
   } else {
     "`n(completed on its own)" | Out-File -Append -FilePath $log -Encoding utf8
   }
   ollama stop <model>
   ```

   Run this as a single background tool call so it doesn't block the rest of
   the conversation. Report status honestly if asked while it's running:
   check whether the temp file is still growing rather than guessing.

3. **Log format.** One file per question by default:
   `.deepseek/convos/deepthink-<yyyyMMdd-HHmmss>.md`, containing `## Q: ...`
   followed by the full reply. If the user wants a running back-and-forth in
   one transcript, append to the same file across calls instead of starting
   a new one each time.

4. **Strip terminal noise before reading the log back.** Ollama's progress
   spinner writes ANSI escape codes into captured output. Clean before
   reading:

   ```bash
   sed -E 's/\x1b\[[0-9;]*[a-zA-Z]//g; s/\x1b[<=>]//g; s/[?][0-9]+[hl]//g' <file> \
     | tr -d '\r' | grep -v '^\s*$'
   ```

5. **Flush the model after use if the machine is memory-constrained.**
   `ollama stop <model>` unloads it. Ask the user once whether their machine
   needs this (small RAM budgets do); if so, do it after every call even if
   another call feels imminent.

6. **Never trust the reply uncritically.** Treat it as a second opinion to
   weigh, not a settled answer. If it hedges without deriving anything, or
   reaches a conclusion its own reasoning doesn't support, say so plainly and
   do the derivation independently rather than relaying a weak answer as if
   it were a finding. A confidently-wrong local-model answer is worse than no
   answer. Verify anything load-bearing a second way before acting on it.

## What this skill is not

Not a substitute for actually reasoning through a hard problem. Use it to
get an independent pass at something, to catch what a single train of
thought might miss, or to think out loud somewhere that isn't a hosted API.
Never use it as a shortcut past doing the work.
