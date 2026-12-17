# Event record for a perceptible XR action

Section 5.4 proposes the following observables. This specification is illustrative. The included fixtures test timing logic only. They are separate from the 64 coded decisions and from any evidence of human benefit.

| Field family | Record at the decision boundary |
|---|---|
| Linkage | Pseudonymous session, trial, event ID, parent decision ID, prior state and recipient. Link simultaneous modalities to the same action when they cannot vary independently. |
| Input | Source, sampling window, capture c, time available, clock and synchronization error. Inputs with availability after the decision cannot be used in a causal replay. |
| Inference | Model version, input modality, inferred state or generated asset identifier, uncertainty if defined, fixed or updated parameters and evidence for any update. |
| Action | Trigger, initiator, alternatives including no change, selected action, decision t, target object, coordinate frame and pose. |
| Delivery | First visible frame v, measured audio or haptic onset where relevant, first invalid target time m, occlusion, suppression, cancellation, device and computation location. |
| Response | Outcome unit, response window relative to v, intervening changes, override, subsequent performance and restoration time. Restrict access to sensitive input streams. |

With a shared clock, delay equals v minus c. The useful interval is half-open. A frame at the instant of target invalidation is late. Mark an invalid or unresolved event explicitly. Keep canceled attempts in the attempted-cue denominator and report the number of unresolved attempts. Missing target validity is distinct from verified validity through the end of observation. If validity is verified until the observation endpoint, that endpoint can serve as the exclusive boundary for an earlier visible frame.

The fixtures intentionally include malformed input and conflicting records. They are test cases, so no success rate should be computed from their distribution. A deployment should document the uncertainty of time alignment. If the expected error straddles the boundary, classify timing as indeterminate or report both classifications as a sensitivity check.

## Bounded clocks and exploratory action choice

Use measurement.py for finite measurement bounds in the same time unit. First check ordering, missingness and cancellation with events.py. Apply interval logic only to otherwise valid visible attempts. When timing is indeterminate, give lower and upper shares under the two possible classifications and retain separate counts of canceled, missing and invalid traces. Synchronize display and pose traces to a shared pulse before and after runs. Store actual marker location, photodiode threshold, scan direction, camera exposure or sampling period, clock transformation and maximum residual. Log predicted and measured times in different fields. For multiple users store each recipient's local clock mapping and visibility times.

For each eligible decision store policy version, feasible set after safety restrictions, blocked actions and reasons, post-mask probabilities, sampled action, its probability, no-change availability, exploration mode, later veto, delivered action and follow-up window. If a required action has zero support, restrict the estimand or collect new randomized data. Do not extrapolate. The example functions compute single-event contributions to IPS and doubly robust estimates, without uncertainty estimates or sequential correction. With a human veto they target assignment rather than actual exposure. No participant results are encoded in the tests.

## Reproducing Section 8.2

Run python policy_example.py. The four rows of results/synthetic_policy_events.csv use the same eligible context and a common simulated clock. The no-change row has no optical onset. To include both assignments in the same estimand, define binary success during a two-second window beginning at decision time for both actions. Timing values are synthetic. The selected action has probability 0.5 under logging. The target probabilities are 0.75 for cue and 0.25 for no change. Fixed Q values are 0.6 and 0.2 respectively. Use all four rows, including no change. IPS contributions are 1.5, 0, 1.5, 0. DR contributions are 1.1, −0.4, 1.1, 0.4. Taking column means gives IPS 0.75 and DR 0.55. The weight sum is 5 and the sum of squared weights is 7, yielding an effective sample size of 25/7. This calculation estimates no reviewed system’s value.

## Example event file

event.schema.json is a draft 2020-12 JSON Schema for one event. synthetic_traces.json is an array of five invented examples, each conforming to that schema. check_events.py also tests event order, choice membership, cancellation, synchronization and deadline logic. The 1 ms residual budget is illustrative. The timing uncertainty bounds must already include clock error. A measured trace would require external acquisition and validation. Never use the examples as headset measurements. A null probability precludes ordinary propensity weighting. A missing or suppressed delivery has no onset. Each channel may have a separate record with linked event identifiers. Response time is the absolute time on the common clock.
