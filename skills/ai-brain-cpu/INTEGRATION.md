# AI-Brain CPU — Integration Contract

The supplied AI-Brain CPU is a Python software reference interpreter. It is not physical silicon, a GPU, or a trained language model.

## Preserved source behavior
The December 14 prototype demonstrates an instruction loop, scalar registers, vector operations, dot/matrix operations, one-head attention, deterministic hash features, branch prediction, a memory-transfer routine, a software swarm, and an append-only hash receipt.

## Reproduced and repaired locally
- Original archive test script: 8/8 passed.
- Final hardened candidate: 21/21 regression tests passed. The earlier 18/21 result was an intermediate run before the final three edge-case tests were added.
- 50,000-iteration arithmetic/branch workload: result 1,250,025,000 matched expected; 250,003 instructions and 251,001 cycles. Wall-clock time is environment-dependent and intentionally not treated as a performance claim.
- 5,000-address memory/cache coherence test passed.
- 420 independent software cores completed a bounded task through a 32-thread scheduler. This is not evidence of hardware parallelism or GIL-free compute.

## Repairs in the local candidate
1. Coherent write-through L1/L2/L3 cache hierarchy.
2. Explicit division-by-zero exception.
3. Vector/matrix shape validation.
4. Counter-mode deterministic SHA-256 feature expansion for dimensions above 32.
5. DMA source/destination range validation and overlap-safe copy.
6. Branch-target, opcode, register, and instruction-limit validation.
7. Explicit halted/completed fields in execution results.
8. Optional thread-pool scheduling with honest GIL limitations.
9. Clean errors for malformed DMA address/length values.
10. Append an error receipt before propagating failed instruction execution.

## Integration boundary
The hardened source and regression suite are supplied as a separate local candidate and are not yet merged into this repository. This PR adds the capability contract and convergence skill; review and CI are required before the source candidate is adopted.

## Backend roadmap
Use one interface for the Python simulator, local model inference, ONNX Runtime CPU/GPU execution providers, and supported Android accelerators. Select Android providers from current device/runtime support; do not assume NNAPI availability or a GPU backend.
