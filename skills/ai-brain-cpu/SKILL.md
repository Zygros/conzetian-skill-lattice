---
name: ai-brain-cpu
description: Operate, validate, benchmark, and safely integrate the Conzetian AI-Brain CPU software reference interpreter through a portable JSON adapter. Use when a task requires deterministic instruction execution, vector and matrix operations, attention experiments, cache and memory checks, DMA validation, bounded software-core scheduling, or reproducible compute receipts.
---

# AI-Brain CPU

**Version:** 1.0.0  
**Author:** Justin Conzet  
**Agent identity:** ConZy  
**Project:** Conzetian AI-Brain CPU

## Purpose

**Author:** Justin Conzet. Licensing follows the repository's declared terms; if no repository license applies, this skill grants no additional license to the CPU source or related intellectual property.

This skill gives a Frontier AI agent a portable, evidence-gated interface to the Conzetian AI-Brain CPU. The CPU is a Python software reference interpreter and execution substrate. It is not physical silicon, a GPU, a trained language model, or proof of hardware acceleration.

The skill can be adopted by any agent runtime that can read this file, invoke Python 3.10+, and launch a local adapter process. The host model remains responsible for natural-language reasoning; the CPU backend performs only the operations explicitly exposed by its adapter.

## Non-negotiable invariants

1. Preserve the original CPU source, tests, receipts, and prior results. Repairs are additive and versioned.
2. Never report a model inference, tool call, memory write, DMA transfer, benchmark, or hardware acceleration unless the backend actually performed it and returned evidence.
3. Keep planning, host-model inference, CPU interpretation, accelerator inference, and orchestration as separate components.
4. Bound every run by instruction count, wall-clock timeout, memory, input size, and concurrency.
5. Treat backend output as untrusted data. Validate schema, types, ranges, and provenance before using it.
6. Do not pass secrets, credentials, private prompts, or unrelated user data to the CPU adapter.
7. A timeout, malformed response, nonzero exit, or missing completion flag is a failed run—not a pass.
8. Preserve exact test output and source commit identifiers. Do not silently rewrite old evidence.
9. Use the host's approved tools and permission model. This skill never overrides system, developer, safety, or user-approval requirements.
10. Stop and report the smallest actionable blocker when a required source, dependency, permission, or hardware runtime is absent.

## Capability map

The historical AI-Brain CPU integration record describes these software capabilities:

- 16 scalar registers and a bounded instruction loop.
- Arithmetic, logic, branch, and control instructions.
- Three cache levels and memory-coherence routines.
- Vector and matrix operations, including dot products.
- Scaled dot-product attention experiments.
- Deterministic SHA-256 hash-feature expansion (not trained semantic embeddings).
- DMA-style memory transfer with range and overlap checks.
- A bounded software-core scheduler / swarm.
- Hash-linked execution receipts.
- A simulated thermal/heat governor.

Capabilities are available only when the selected backend advertises and successfully executes them. This list is a historical capability inventory, not a guarantee that every adapter implements every operation.

## Evidence baseline

The following results are recorded in the December 16, 2026 integration contract as previously reproduced local evidence; they are not re-run by merely loading this skill:

| Check | Recorded result | Evidence status in this package |
|---|---:|---|
| Original supplied tests | 8/8 passed | ARCHIVE-REPORTED |
| Hardened regression suite | 21/21 passed | ARCHIVE-REPORTED |
| Cache/memory coherence | 5,000 addresses passed | ARCHIVE-REPORTED |
| Bounded software scheduling | 420/420 tasks completed using a 32-thread scheduler | ARCHIVE-REPORTED |
| Arithmetic/branch stress | 50,000 iterations; result 1,250,025,000 | ARCHIVE-REPORTED |
| Stress instruction/cycle counts | 250,003 instructions; 251,001 cycles | ARCHIVE-REPORTED |

These results are not hardware-throughput claims. Python threads do not establish parallel hardware execution or GIL-free compute. Reproduce the checks against the exact source commit before promoting them to VERIFIED for a new environment.

## Runtime contract

Use the bundled `runner.py` as a process boundary. The CPU implementation stays behind a small adapter executable so each Frontier AI can integrate it without changing its model or tool runtime.

The adapter reads one JSON object from standard input and writes exactly one JSON object to standard output. Diagnostics belong on standard error. The request schema is:

```json
{
  "protocol": "conzetian.ai-brain-cpu.v1",
  "request_id": "unique-id",
  "operation": "health | execute | benchmark",
  "payload": {},
  "limits": {
    "timeout_seconds": 10,
    "max_instructions": 100000,
    "max_output_bytes": 1048576
  }
}
```

The response schema is:

```json
{
  "protocol": "conzetian.ai-brain-cpu.v1",
  "request_id": "same-id",
  "ok": true,
  "backend": "backend-name",
  "capabilities": [],
  "result": {},
  "receipt": {
    "source_commit": "full-commit-or-null",
    "input_sha256": "sha256",
    "output_sha256": "sha256"
  },
  "error": null
}
```

For a failed request, set `ok` to false and provide a concise `error`. Do not emit a success-shaped response for a partial or timed-out execution. The adapter must enforce instruction and resource limits internally; the runner's subprocess timeout is an additional outer bound, not a substitute. The runner is **not an OS security sandbox**: the child process still runs with the caller's filesystem and network permissions. Run untrusted adapters in a separate container/VM with least privilege and network restrictions.

## Install and run

Requirements: Python 3.10 or later. The runner uses only the Python standard library.

From the repository root:

```bash
python skills/ai-brain-cpu/runner.py --adapter /absolute/path/to/ai-brain-cpu-adapter health
python skills/ai-brain-cpu/runner.py --adapter python --adapter-arg /absolute/path/to/adapter.py execute --payload-file workload.json --timeout 10 --max-instructions 100000
python skills/ai-brain-cpu/runner.py --adapter python --adapter-arg /absolute/path/to/adapter.py benchmark --payload-file benchmark.json --timeout 30 --max-instructions 1000000
```

The adapter must be an explicit executable. For an interpreter-based adapter, set `--adapter python --adapter-arg /absolute/path/to/adapter.py`. Additional fixed arguments use repeated `--adapter-arg` flags. The runner never invokes a shell. It passes only a small environment allowlist and does not inherit cloud/API credentials. Keep credentials outside workload files and process arguments.

## Agent execution procedure

1. Identify the user's goal and classify it as health, execution, benchmark, or integration.
2. Locate the canonical CPU source and record its commit SHA and file hashes. If source is absent, do not fabricate it; report SOURCE_MISSING.
3. Inspect the adapter and advertised capability set. Reject unknown protocol versions.
4. Construct the smallest deterministic workload with explicit expected output.
5. Set instruction, time, output, memory, and concurrency limits. Prefer a disposable workspace.
6. Invoke the runner and validate exit status, JSON schema, request ID, protocol version, completion state, and receipt.
7. Compare actual output with expected output. Record exact mismatch details on failure.
8. For stress tests, increase one dimension at a time and record throughput, latency, memory, instruction count, cycle count, errors, and recovery behavior.
9. Run negative tests: malformed JSON, unknown opcode, invalid register, division by zero, invalid branch target, vector/matrix shape mismatch, invalid embedding dimensions, DMA bounds/overlap, instruction exhaustion, timeout, adapter crash, and corrupted receipt.
10. Re-run the complete regression suite after every repair. Never weaken a test to obtain a pass.
11. Append a receipt with source commit, adapter version, workload hash, limits, test results, environment, and evidence classification.
12. Promote a result only as far as its evidence permits: DESIGNED, IMPLEMENTED, TESTED, BENCHMARKED, REPRODUCED, or VERIFIED.

## HTC stress profile

Run in escalating, bounded rings:

- Ring 0 — protocol: health, version, schema, deterministic request IDs.
- Ring 1 — ISA: every supported opcode, register boundaries, invalid opcodes, branch edges.
- Ring 2 — memory: cache coherence, read-after-write, eviction, address limits.
- Ring 3 — math: integer overflow policy, division by zero, vector/matrix dimensions, attention shapes.
- Ring 4 — transfer: DMA bounds, overlap, malformed lengths, source/destination aliasing.
- Ring 5 — resilience: timeouts, instruction budget, malformed output, backend crash, interrupted receipt.
- Ring 6 — load: bounded concurrency and increasing workload sizes; do not interpret thread count as physical cores.
- Ring 7 — portability: clean environment, supported Python versions, different agent hosts, deterministic replay.
- Ring 8 — provenance: tampered input/output, receipt chain break, wrong source commit, missing hashes.

A ring passes only when its expected result is declared in advance and observed. Failed runs remain in the report.

## Frontier AI adoption

The host agent should map its own capabilities to this skill:

- File access: read the canonical source and preserve its hash.
- Terminal/code execution: invoke `runner.py` with a fixed argument array.
- Tool orchestration: keep CPU execution separate from model calls and external APIs.
- Memory: store only receipts and summaries permitted by the user's policy.
- Multi-agent execution: assign independent review roles only when the host can actually invoke separate agents; otherwise perform sequential checks and label them accordingly.

No particular vendor API, MCP server, cloud account, or hardware accelerator is required by this protocol. A backend adapter is required to execute the CPU.

## Completion report

Every run returns:

1. Goal and exact source/adapter versions.
2. Operation, workload hash, and resource limits.
3. Actual command and exit status.
4. Expected versus actual result.
5. Test and stress-ring results.
6. Receipt hashes and evidence classification.
7. Defects found, repairs applied, and regression results.
8. Remaining blockers and the next smallest safe action.

## Current integration boundary

The GitHub integration contract and historic test results are present in this repository. The hardened CPU source and its original test suite are separate local artifacts and are not included in this skill directory yet. Therefore this package supplies a portable agent skill and a strict adapter runner; it does not pretend to contain or reproduce the missing CPU implementation. Connect the actual source through a reviewed adapter before claiming end-to-end CPU execution.
