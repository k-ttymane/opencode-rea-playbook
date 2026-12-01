# Performance and timing analysis

Trace actual behavior from input to output. Identify clock source, units, wraparound, scheduling policy, timers, event delivery, queues, processing time and output/presentation separately. A declared API, config key or constant is not proof of an active limiter.

Compare modes through their use sites, not merely settings load/save. Distinguish target rate, achieved cadence, throughput and latency. For UI/rendering, distinguish state update, positioning, drawing and presentation; animation duration should not inadvertently depend on update count. For services, separate compute, I/O, queueing, backpressure and synchronization. For real-time systems, consider deadlines, jitter and missed work.

Verify high-resolution time measurement separately from scheduling. Preserve thread affinity, ownership, lifetime, reentrancy, cleanup, ordering and correctness. Avoid busy waiting unless explicitly justified. Prefer the smallest evidence-backed change.

Propose measurements for the actual system and workload: baseline and candidate, elapsed time, distributions, resource usage, correctness and regression tests. Never present theoretical frequency or static analysis as a measured result. A configured limit or documented API ceiling is not a guaranteed delivered rate; account for quantization, scheduling delays, queues and downstream processing. Subjective observations can motivate tests, but cannot establish exact numerical cadence. Test competing causes with the same workload and change one variable at a time. Runtime tests require appropriate authorization and a controlled environment.
