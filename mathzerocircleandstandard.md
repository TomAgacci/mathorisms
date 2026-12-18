# Mathorisms: Regular Mathematics and Zero Circle Equivalents

## HSN Quantitative Engine, provisional mapping

This is a **grammar-based reconstruction** of the supplied A–Z collection (50 entries per letter). It preserves the 260 headwords and uses the supplied recurring sentence patterns; individual phrase combinations may differ from the pasted order or wording.

**Regular mathematics** interprets the proposition, not a proof of universal truth. **HSN** here means an operational text-scoring vector: H = harm/risk cues, S = support/value cues, N = necessity/constraint cues. This is a provisional convention, not a verified definition of the user’s original HSN system.

For a text with cue counts capped at 9: `q = H + 2*S + 3*N`, and **Zero Circle** `ZC = q mod 9`. Zero residues are permitted. Scores measure lexical cues, not truth.


## A

### A-01: Absence can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### A-02: Absence is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### A-03: Absence grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### A-04: Absence should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### A-05: Absence is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### A-06: Advice leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### A-07: Advice can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### A-08: Advice is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### A-09: Advice is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### A-10: Advice teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### A-11: Agreement may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### A-12: Agreement is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### A-13: Agreement is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### A-14: Agreement may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### A-15: Agreement cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### A-16: Ambition is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### A-17: Ambition turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### A-18: Ambition is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### A-19: Ambition can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### A-20: Ambition looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### A-21: Anger is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### A-22: Anger grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### A-23: Anger should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### A-24: Anger is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### A-25: Anger has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### A-26: Anxiety can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### A-27: Anxiety is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### A-28: Anxiety is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### A-29: Anxiety teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### A-30: Anxiety loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### A-31: Appetite is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### A-32: Appetite is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### A-33: Appetite may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### A-34: Appetite cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### A-35: Appetite makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### A-36: Art turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### A-37: Art is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### A-38: Art can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### A-39: Art looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### A-40: Art finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### A-41: Attention grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### A-42: Attention should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### A-43: Attention is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### A-44: Attention has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### A-45: Attention often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### A-46: Authority is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### A-47: Authority is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### A-48: Authority teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### A-49: Authority loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### A-50: Authority can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`


## B

### B-01: Balance cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### B-02: Balance makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### B-03: Balance leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### B-04: Balance can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### B-05: Balance is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### B-06: Bargains looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### B-07: Bargains finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### B-08: Bargains may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### B-09: Bargains is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### B-10: Bargains is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### B-11: Beauty has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### B-12: Beauty often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### B-13: Beauty is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### B-14: Beauty turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### B-15: Beauty is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### B-16: Belief loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### B-17: Belief can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### B-18: Belief is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### B-19: Belief grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### B-20: Belief should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### B-21: Betrayal makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### B-22: Betrayal leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### B-23: Betrayal can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### B-24: Betrayal is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### B-25: Betrayal is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### B-26: Borders finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### B-27: Borders may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### B-28: Borders is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### B-29: Borders is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### B-30: Borders may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### B-31: Bravery often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### B-32: Bravery is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### B-33: Bravery turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### B-34: Bravery is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### B-35: Bravery can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### B-36: Bread can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### B-37: Bread is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### B-38: Bread grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### B-39: Bread should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### B-40: Bread is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### B-41: Bridges leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### B-42: Bridges can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### B-43: Bridges is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### B-44: Bridges is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### B-45: Bridges teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### B-46: Business may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### B-47: Business is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### B-48: Business is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### B-49: Business may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### B-50: Business cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`


## C

### C-01: Caution is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### C-02: Caution can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### C-03: Caution looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### C-04: Caution finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### C-05: Caution may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### C-06: Certainty should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### C-07: Certainty is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### C-08: Certainty has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### C-09: Certainty often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### C-10: Certainty is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### C-11: Change is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### C-12: Change teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### C-13: Change loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### C-14: Change can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### C-15: Change is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### C-16: Charity may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### C-17: Charity cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### C-18: Charity makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### C-19: Charity leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### C-20: Charity can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### C-21: Choice can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### C-22: Choice looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### C-23: Choice finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### C-24: Choice may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### C-25: Choice is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### C-26: Clarity is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### C-27: Clarity has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### C-28: Clarity often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### C-29: Clarity is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### C-30: Clarity turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### C-31: Comfort teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,3,0)`; `q=0+2×3+3×0=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### C-32: Comfort loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,2,2)`; `q=0+2×2+3×2=10`
- **Zero Circle:** `ZC=10 mod 9=1`

### C-33: Comfort can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### C-34: Comfort is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### C-35: Comfort grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,2,1)`; `q=0+2×2+3×1=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### C-36: Courage cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### C-37: Courage makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### C-38: Courage leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### C-39: Courage can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### C-40: Courage is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### C-41: Curiosity looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### C-42: Curiosity finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### C-43: Curiosity may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### C-44: Curiosity is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### C-45: Curiosity is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### C-46: Custom has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### C-47: Custom often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### C-48: Custom is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### C-49: Custom turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### C-50: Custom is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`


## D

### D-01: Danger is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### D-02: Danger grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### D-03: Danger should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### D-04: Danger is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### D-05: Danger has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### D-06: Debt can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### D-07: Debt is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### D-08: Debt is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### D-09: Debt teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### D-10: Debt loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### D-11: Decency is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### D-12: Decency is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### D-13: Decency may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### D-14: Decency cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### D-15: Decency makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### D-16: Delay turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### D-17: Delay is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### D-18: Delay can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### D-19: Delay looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### D-20: Delay finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### D-21: Desire grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### D-22: Desire should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### D-23: Desire is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### D-24: Desire has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### D-25: Desire often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### D-26: Discipline is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### D-27: Discipline is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### D-28: Discipline teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### D-29: Discipline loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### D-30: Discipline can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### D-31: Distance is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### D-32: Distance may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### D-33: Distance cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### D-34: Distance makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### D-35: Distance leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### D-36: Doubt is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### D-37: Doubt can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### D-38: Doubt looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### D-39: Doubt finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### D-40: Doubt may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### D-41: Dreams should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### D-42: Dreams is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### D-43: Dreams has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### D-44: Dreams often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### D-45: Dreams is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### D-46: Duty is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### D-47: Duty teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### D-48: Duty loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### D-49: Duty can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### D-50: Duty is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`


## E

### E-01: Effort makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### E-02: Effort leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### E-03: Effort can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### E-04: Effort is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### E-05: Effort is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### E-06: Ego finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### E-07: Ego may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### E-08: Ego is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### E-09: Ego is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### E-10: Ego may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### E-11: Empathy often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### E-12: Empathy is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### E-13: Empathy turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### E-14: Empathy is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### E-15: Empathy can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### E-16: Endurance can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### E-17: Endurance is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### E-18: Endurance grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### E-19: Endurance should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### E-20: Endurance is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### E-21: Envy leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### E-22: Envy can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### E-23: Envy is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### E-24: Envy is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### E-25: Envy teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### E-26: Equality may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### E-27: Equality is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### E-28: Equality is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### E-29: Equality may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### E-30: Equality cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### E-31: Errors is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### E-32: Errors turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### E-33: Errors is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### E-34: Errors can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### E-35: Errors looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### E-36: Excuses is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### E-37: Excuses grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### E-38: Excuses should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### E-39: Excuses is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### E-40: Excuses has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### E-41: Expectations can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### E-42: Expectations is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### E-43: Expectations is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### E-44: Expectations teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### E-45: Expectations loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### E-46: Experience is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### E-47: Experience is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### E-48: Experience may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### E-49: Experience cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### E-50: Experience makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`


## F

### F-01: Failure can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### F-02: Failure looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### F-03: Failure finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### F-04: Failure may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### F-05: Failure is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### F-06: Fame is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### F-07: Fame has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### F-08: Fame often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### F-09: Fame is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### F-10: Fame turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### F-11: Fear teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(1,2,0)`; `q=1+2×2+3×0=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### F-12: Fear loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(1,1,2)`; `q=1+2×1+3×2=9`
- **Zero Circle:** `ZC=9 mod 9=0`

### F-13: Fear can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### F-14: Fear is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### F-15: Fear grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### F-16: Fidelity cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### F-17: Fidelity makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### F-18: Fidelity leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### F-19: Fidelity can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### F-20: Fidelity is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### F-21: Fire looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### F-22: Fire finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### F-23: Fire may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### F-24: Fire is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### F-25: Fire is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### F-26: Flattery has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### F-27: Flattery often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### F-28: Flattery is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### F-29: Flattery turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### F-30: Flattery is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### F-31: Fortune loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### F-32: Fortune can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### F-33: Fortune is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### F-34: Fortune grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### F-35: Fortune should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### F-36: Freedom makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### F-37: Freedom leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### F-38: Freedom can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### F-39: Freedom is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### F-40: Freedom is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### F-41: Friendship finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### F-42: Friendship may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### F-43: Friendship is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### F-44: Friendship is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### F-45: Friendship may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### F-46: Futures often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### F-47: Futures is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### F-48: Futures turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### F-49: Futures is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### F-50: Futures can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`


## G

### G-01: Generosity grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### G-02: Generosity should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### G-03: Generosity is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### G-04: Generosity has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### G-05: Generosity often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### G-06: Genius is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### G-07: Genius is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### G-08: Genius teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### G-09: Genius loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### G-10: Genius can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### G-11: Gossip is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### G-12: Gossip may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### G-13: Gossip cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### G-14: Gossip makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### G-15: Gossip leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### G-16: Grace is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### G-17: Grace can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### G-18: Grace looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### G-19: Grace finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### G-20: Grace may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### G-21: Gratitude should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### G-22: Gratitude is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### G-23: Gratitude has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### G-24: Gratitude often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### G-25: Gratitude is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### G-26: Greed is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### G-27: Greed teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### G-28: Greed loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### G-29: Greed can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### G-30: Greed is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### G-31: Grief may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### G-32: Grief cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### G-33: Grief makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### G-34: Grief leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### G-35: Grief can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### G-36: Grit can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### G-37: Grit looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### G-38: Grit finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### G-39: Grit may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### G-40: Grit is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### G-41: Growth is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### G-42: Growth has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### G-43: Growth often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### G-44: Growth is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### G-45: Growth turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### G-46: Guidance teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### G-47: Guidance loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### G-48: Guidance can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### G-49: Guidance is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### G-50: Guidance grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`


## H

### H-01: Habit leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### H-02: Habit can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### H-03: Habit is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### H-04: Habit is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### H-05: Habit teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### H-06: Happiness may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### H-07: Happiness is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### H-08: Happiness is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### H-09: Happiness may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### H-10: Happiness cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### H-11: Haste is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### H-12: Haste turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### H-13: Haste is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### H-14: Haste can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### H-15: Haste looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### H-16: Hatred is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### H-17: Hatred grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### H-18: Hatred should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### H-19: Hatred is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### H-20: Hatred has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### H-21: Healing can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### H-22: Healing is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### H-23: Healing is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### H-24: Healing teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### H-25: Healing loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### H-26: History is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### H-27: History is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### H-28: History may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### H-29: History cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### H-30: History makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### H-31: Honesty turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### H-32: Honesty is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### H-33: Honesty can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### H-34: Honesty looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### H-35: Honesty finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### H-36: Honor grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### H-37: Honor should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### H-38: Honor is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### H-39: Honor has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### H-40: Honor often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### H-41: Hope is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### H-42: Hope is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### H-43: Hope teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### H-44: Hope loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### H-45: Hope can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### H-46: Humility is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### H-47: Humility may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### H-48: Humility cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### H-49: Humility makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### H-50: Humility leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`


## I

### I-01: Ideas looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### I-02: Ideas finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### I-03: Ideas may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### I-04: Ideas is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### I-05: Ideas is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### I-06: Ignorance has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### I-07: Ignorance often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### I-08: Ignorance is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### I-09: Ignorance turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### I-10: Ignorance is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### I-11: Illusions loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### I-12: Illusions can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### I-13: Illusions is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### I-14: Illusions grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### I-15: Illusions should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### I-16: Imagination makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### I-17: Imagination leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### I-18: Imagination can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### I-19: Imagination is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### I-20: Imagination is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### I-21: Impatience finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### I-22: Impatience may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### I-23: Impatience is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### I-24: Impatience is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### I-25: Impatience may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### I-26: Independence often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### I-27: Independence is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### I-28: Independence turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### I-29: Independence is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### I-30: Independence can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### I-31: Influence can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### I-32: Influence is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### I-33: Influence grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### I-34: Influence should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### I-35: Influence is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### I-36: Injustice leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### I-37: Injustice can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### I-38: Injustice is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### I-39: Injustice is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### I-40: Injustice teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### I-41: Insight may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### I-42: Insight is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### I-43: Insight is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### I-44: Insight may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### I-45: Insight cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### I-46: Integrity is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### I-47: Integrity turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### I-48: Integrity is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### I-49: Integrity can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### I-50: Integrity looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`


## J

### J-01: Jargon should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### J-02: Jargon is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### J-03: Jargon has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### J-04: Jargon often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### J-05: Jargon is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### J-06: Jealousy is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### J-07: Jealousy teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### J-08: Jealousy loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### J-09: Jealousy can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### J-10: Jealousy is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### J-11: Jests may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### J-12: Jests cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### J-13: Jests makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### J-14: Jests leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### J-15: Jests can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### J-16: Jobs can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### J-17: Jobs looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### J-18: Jobs finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### J-19: Jobs may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### J-20: Jobs is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### J-21: Journalism is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### J-22: Journalism has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### J-23: Journalism often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### J-24: Journalism is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### J-25: Journalism turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### J-26: Journey teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### J-27: Journey loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### J-28: Journey can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### J-29: Journey is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### J-30: Journey grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### J-31: Joy cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### J-32: Joy makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### J-33: Joy leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### J-34: Joy can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### J-35: Joy is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### J-36: Judges looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### J-37: Judges finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### J-38: Judges may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### J-39: Judges is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### J-40: Judges is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### J-41: Judgment has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### J-42: Judgment often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### J-43: Judgment is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### J-44: Judgment turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### J-45: Judgment is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### J-46: Justice loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### J-47: Justice can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### J-48: Justice is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### J-49: Justice grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### J-50: Justice should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`


## K

### K-01: Keepsakes can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### K-02: Keepsakes is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### K-03: Keepsakes is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### K-04: Keepsakes teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### K-05: Keepsakes loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### K-06: Keys is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### K-07: Keys is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### K-08: Keys may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### K-09: Keys cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### K-10: Keys makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### K-11: Kindness turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### K-12: Kindness is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### K-13: Kindness can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### K-14: Kindness looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### K-15: Kindness finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### K-16: Kings grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### K-17: Kings should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### K-18: Kings is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### K-19: Kings has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### K-20: Kings often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### K-21: Kinship is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### K-22: Kinship is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### K-23: Kinship teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### K-24: Kinship loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### K-25: Kinship can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### K-26: Kitchens is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### K-27: Kitchens may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### K-28: Kitchens cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### K-29: Kitchens makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### K-30: Kitchens leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### K-31: Kites is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### K-32: Kites can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### K-33: Kites looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### K-34: Kites finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### K-35: Kites may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### K-36: Knocks should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### K-37: Knocks is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### K-38: Knocks has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### K-39: Knocks often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### K-40: Knocks is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### K-41: Knots is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### K-42: Knots teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### K-43: Knots loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### K-44: Knots can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### K-45: Knots is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### K-46: Knowledge may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### K-47: Knowledge cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### K-48: Knowledge makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### K-49: Knowledge leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### K-50: Knowledge can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`


## L

### L-01: Labor finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### L-02: Labor may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### L-03: Labor is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### L-04: Labor is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### L-05: Labor may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### L-06: Language often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### L-07: Language is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### L-08: Language turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### L-09: Language is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### L-10: Language can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### L-11: Laughter can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### L-12: Laughter is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### L-13: Laughter grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### L-14: Laughter should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### L-15: Laughter is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### L-16: Law leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### L-17: Law can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### L-18: Law is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### L-19: Law is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### L-20: Law teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### L-21: Leadership may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### L-22: Leadership is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### L-23: Leadership is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### L-24: Leadership may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### L-25: Leadership cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### L-26: Learning is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### L-27: Learning turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### L-28: Learning is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### L-29: Learning can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### L-30: Learning looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### L-31: Liberty is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### L-32: Liberty grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### L-33: Liberty should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### L-34: Liberty is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### L-35: Liberty has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### L-36: Limits can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### L-37: Limits is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### L-38: Limits is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### L-39: Limits teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### L-40: Limits loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### L-41: Logic is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### L-42: Logic is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### L-43: Logic may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### L-44: Logic cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### L-45: Logic makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### L-46: Loyalty turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### L-47: Loyalty is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### L-48: Loyalty can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### L-49: Loyalty looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### L-50: Loyalty finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`


## M

### M-01: Machines is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### M-02: Machines has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### M-03: Machines often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### M-04: Machines is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### M-05: Machines turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### M-06: Manners teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### M-07: Manners loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### M-08: Manners can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### M-09: Manners is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### M-10: Manners grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### M-11: Memory cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### M-12: Memory makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### M-13: Memory leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### M-14: Memory can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### M-15: Memory is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### M-16: Mercy looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### M-17: Mercy finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### M-18: Mercy may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### M-19: Mercy is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### M-20: Mercy is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### M-21: Methods has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### M-22: Methods often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### M-23: Methods is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### M-24: Methods turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### M-25: Methods is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### M-26: Mistakes loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### M-27: Mistakes can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### M-28: Mistakes is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### M-29: Mistakes grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### M-30: Mistakes should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### M-31: Money makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### M-32: Money leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### M-33: Money can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### M-34: Money is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### M-35: Money is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### M-36: Morals finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### M-37: Morals may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### M-38: Morals is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### M-39: Morals is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### M-40: Morals may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### M-41: Motion often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### M-42: Motion is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### M-43: Motion turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### M-44: Motion is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### M-45: Motion can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### M-46: Music can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### M-47: Music is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### M-48: Music grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### M-49: Music should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### M-50: Music is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`


## N

### N-01: Names is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### N-02: Names is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### N-03: Names teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### N-04: Names loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### N-05: Names can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### N-06: Nature is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### N-07: Nature may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### N-08: Nature cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### N-09: Nature makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### N-10: Nature leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### N-11: Necessity is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### N-12: Necessity can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### N-13: Necessity looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### N-14: Necessity finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### N-15: Necessity may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### N-16: Neglect should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### N-17: Neglect is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### N-18: Neglect has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### N-19: Neglect often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### N-20: Neglect is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### N-21: Nerves is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### N-22: Nerves teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### N-23: Nerves loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### N-24: Nerves can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### N-25: Nerves is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### N-26: News may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### N-27: News cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### N-28: News makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### N-29: News leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### N-30: News can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### N-31: Nobility can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### N-32: Nobility looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### N-33: Nobility finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### N-34: Nobility may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### N-35: Nobility is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### N-36: Noise is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### N-37: Noise has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### N-38: Noise often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### N-39: Noise is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### N-40: Noise turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### N-41: Novelty teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### N-42: Novelty loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### N-43: Novelty can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### N-44: Novelty is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### N-45: Novelty grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### N-46: Numbers cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### N-47: Numbers makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### N-48: Numbers leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### N-49: Numbers can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### N-50: Numbers is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`


## O

### O-01: Obedience may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### O-02: Obedience is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### O-03: Obedience is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### O-04: Obedience may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### O-05: Obedience cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### O-06: Observation is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### O-07: Observation turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### O-08: Observation is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### O-09: Observation can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### O-10: Observation looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### O-11: Obstacles is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### O-12: Obstacles grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### O-13: Obstacles should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### O-14: Obstacles is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### O-15: Obstacles has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### O-16: Odds can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### O-17: Odds is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### O-18: Odds is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### O-19: Odds teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### O-20: Odds loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### O-21: Offers is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### O-22: Offers is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### O-23: Offers may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### O-24: Offers cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### O-25: Offers makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### O-26: Opinions turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### O-27: Opinions is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### O-28: Opinions can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### O-29: Opinions looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### O-30: Opinions finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### O-31: Opportunity grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### O-32: Opportunity should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### O-33: Opportunity is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### O-34: Opportunity has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### O-35: Opportunity often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### O-36: Order is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### O-37: Order is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### O-38: Order teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### O-39: Order loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### O-40: Order can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### O-41: Origins is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### O-42: Origins may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### O-43: Origins cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### O-44: Origins makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### O-45: Origins leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### O-46: Ownership is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### O-47: Ownership can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### O-48: Ownership looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### O-49: Ownership finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### O-50: Ownership may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`


## P

### P-01: Patience has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### P-02: Patience often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### P-03: Patience is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### P-04: Patience turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### P-05: Patience is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### P-06: Peace loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### P-07: Peace can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### P-08: Peace is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### P-09: Peace grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### P-10: Peace should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### P-11: Perception makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### P-12: Perception leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### P-13: Perception can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### P-14: Perception is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### P-15: Perception is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### P-16: Persistence finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### P-17: Persistence may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### P-18: Persistence is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### P-19: Persistence is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### P-20: Persistence may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### P-21: Plans often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### P-22: Plans is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### P-23: Plans turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### P-24: Plans is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### P-25: Plans can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### P-26: Pleasure can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### P-27: Pleasure is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### P-28: Pleasure grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### P-29: Pleasure should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### P-30: Pleasure is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### P-31: Poverty leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### P-32: Poverty can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### P-33: Poverty is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### P-34: Poverty is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### P-35: Poverty teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### P-36: Power may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### P-37: Power is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### P-38: Power is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### P-39: Power may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### P-40: Power cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### P-41: Pride is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### P-42: Pride turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(2,0,2)`; `q=2+2×0+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### P-43: Pride is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### P-44: Pride can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### P-45: Pride looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(2,0,0)`; `q=2+2×0+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### P-46: Promises is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### P-47: Promises grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### P-48: Promises should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### P-49: Promises is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### P-50: Promises has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`


## Q

### Q-01: Quality is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### Q-02: Quality teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### Q-03: Quality loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### Q-04: Quality can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### Q-05: Quality is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### Q-06: Quarrels may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### Q-07: Quarrels cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### Q-08: Quarrels makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### Q-09: Quarrels leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### Q-10: Quarrels can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### Q-11: Questions can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### Q-12: Questions looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### Q-13: Questions finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### Q-14: Questions may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### Q-15: Questions is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### Q-16: Quests is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### Q-17: Quests has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### Q-18: Quests often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### Q-19: Quests is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### Q-20: Quests turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### Q-21: Queues teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### Q-22: Queues loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### Q-23: Queues can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### Q-24: Queues is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### Q-25: Queues grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### Q-26: Quicksand cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### Q-27: Quicksand makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### Q-28: Quicksand leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### Q-29: Quicksand can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### Q-30: Quicksand is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### Q-31: Quiet looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### Q-32: Quiet finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### Q-33: Quiet may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### Q-34: Quiet is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### Q-35: Quiet is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### Q-36: Quirks has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### Q-37: Quirks often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### Q-38: Quirks is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### Q-39: Quirks turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### Q-40: Quirks is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### Q-41: Quotas loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### Q-42: Quotas can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### Q-43: Quotas is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### Q-44: Quotas grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### Q-45: Quotas should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### Q-46: Quotes makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### Q-47: Quotes leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### Q-48: Quotes can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### Q-49: Quotes is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### Q-50: Quotes is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`


## R

### R-01: Reason is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### R-02: Reason is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### R-03: Reason may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### R-04: Reason cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### R-05: Reason makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### R-06: Rebellion turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### R-07: Rebellion is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### R-08: Rebellion can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### R-09: Rebellion looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### R-10: Rebellion finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### R-11: Regret grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### R-12: Regret should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### R-13: Regret is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### R-14: Regret has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### R-15: Regret often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### R-16: Reputation is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### R-17: Reputation is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### R-18: Reputation teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### R-19: Reputation loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### R-20: Reputation can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### R-21: Resentment is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### R-22: Resentment may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### R-23: Resentment cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### R-24: Resentment makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### R-25: Resentment leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### R-26: Resilience is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### R-27: Resilience can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### R-28: Resilience looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### R-29: Resilience finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### R-30: Resilience may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### R-31: Respect should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### R-32: Respect is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### R-33: Respect has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### R-34: Respect often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### R-35: Respect is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### R-36: Rest is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### R-37: Rest teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### R-38: Rest loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### R-39: Rest can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### R-40: Rest is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### R-41: Revenge may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### R-42: Revenge cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### R-43: Revenge makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### R-44: Revenge leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### R-45: Revenge can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### R-46: Risk can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### R-47: Risk looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(2,0,0)`; `q=2+2×0+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### R-48: Risk finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### R-49: Risk may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### R-50: Risk is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`


## S

### S-01: Safety often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### S-02: Safety is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### S-03: Safety turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### S-04: Safety is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### S-05: Safety can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### S-06: Secrets can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### S-07: Secrets is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### S-08: Secrets grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### S-09: Secrets should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### S-10: Secrets is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### S-11: Selfishness leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### S-12: Selfishness can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### S-13: Selfishness is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### S-14: Selfishness is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### S-15: Selfishness teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### S-16: Silence may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### S-17: Silence is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### S-18: Silence is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### S-19: Silence may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### S-20: Silence cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### S-21: Skill is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### S-22: Skill turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### S-23: Skill is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### S-24: Skill can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### S-25: Skill looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### S-26: Solitude is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### S-27: Solitude grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### S-28: Solitude should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### S-29: Solitude is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### S-30: Solitude has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### S-31: Speed can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### S-32: Speed is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### S-33: Speed is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### S-34: Speed teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### S-35: Speed loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### S-36: Stories is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### S-37: Stories is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### S-38: Stories may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### S-39: Stories cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### S-40: Stories makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### S-41: Strength turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### S-42: Strength is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### S-43: Strength can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### S-44: Strength looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### S-45: Strength finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### S-46: Success grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### S-47: Success should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### S-48: Success is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### S-49: Success has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### S-50: Success often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`


## T

### T-01: Talent teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### T-02: Talent loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### T-03: Talent can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### T-04: Talent is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### T-05: Talent grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### T-06: Temper cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### T-07: Temper makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### T-08: Temper leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### T-09: Temper can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### T-10: Temper is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### T-11: Time looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### T-12: Time finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### T-13: Time may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### T-14: Time is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### T-15: Time is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### T-16: Timing has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### T-17: Timing often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### T-18: Timing is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### T-19: Timing turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### T-20: Timing is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### T-21: Tolerance loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### T-22: Tolerance can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### T-23: Tolerance is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### T-24: Tolerance grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### T-25: Tolerance should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### T-26: Trade makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### T-27: Trade leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### T-28: Trade can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### T-29: Trade is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### T-30: Trade is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### T-31: Tradition finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### T-32: Tradition may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### T-33: Tradition is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### T-34: Tradition is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### T-35: Tradition may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### T-36: Trials often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### T-37: Trials is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### T-38: Trials turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### T-39: Trials is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### T-40: Trials can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### T-41: Trust can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### T-42: Trust is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### T-43: Trust grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,2,1)`; `q=0+2×2+3×1=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### T-44: Trust should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### T-45: Trust is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,2,1)`; `q=0+2×2+3×1=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### T-46: Truth leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### T-47: Truth can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### T-48: Truth is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### T-49: Truth is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### T-50: Truth teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`


## U

### U-01: Uncertainty is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### U-02: Uncertainty may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### U-03: Uncertainty cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### U-04: Uncertainty makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### U-05: Uncertainty leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### U-06: Underdogs is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### U-07: Underdogs can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### U-08: Underdogs looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### U-09: Underdogs finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### U-10: Underdogs may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### U-11: Understanding should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### U-12: Understanding is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### U-13: Understanding has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### U-14: Understanding often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### U-15: Understanding is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### U-16: Unity is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### U-17: Unity teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### U-18: Unity loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### U-19: Unity can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### U-20: Unity is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### U-21: Unrest may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### U-22: Unrest cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### U-23: Unrest makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### U-24: Unrest leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### U-25: Unrest can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### U-26: Upheaval can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### U-27: Upheaval looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### U-28: Upheaval finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### U-29: Upheaval may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### U-30: Upheaval is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### U-31: Urgency is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### U-32: Urgency has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### U-33: Urgency often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### U-34: Urgency is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### U-35: Urgency turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### U-36: Usefulness teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### U-37: Usefulness loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### U-38: Usefulness can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### U-39: Usefulness is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### U-40: Usefulness grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### U-41: Utility cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### U-42: Utility makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### U-43: Utility leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### U-44: Utility can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### U-45: Utility is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### U-46: Utopia looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### U-47: Utopia finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### U-48: Utopia may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### U-49: Utopia is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### U-50: Utopia is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`


## V

### V-01: Valor is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### V-02: Valor turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### V-03: Valor is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### V-04: Valor can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### V-05: Valor looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### V-06: Vanity is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### V-07: Vanity grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### V-08: Vanity should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### V-09: Vanity is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### V-10: Vanity has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### V-11: Variety can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### V-12: Variety is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### V-13: Variety is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### V-14: Variety teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### V-15: Variety loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### V-16: Velocity is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### V-17: Velocity is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### V-18: Velocity may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### V-19: Velocity cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### V-20: Velocity makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### V-21: Vengeance turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### V-22: Vengeance is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### V-23: Vengeance can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### V-24: Vengeance looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### V-25: Vengeance finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### V-26: Victory grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### V-27: Victory should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### V-28: Victory is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### V-29: Victory has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### V-30: Victory often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### V-31: Vigilance is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### V-32: Vigilance is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### V-33: Vigilance teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### V-34: Vigilance loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### V-35: Vigilance can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### V-36: Virtue is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### V-37: Virtue may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### V-38: Virtue cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### V-39: Virtue makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### V-40: Virtue leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### V-41: Vision is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### V-42: Vision can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### V-43: Vision looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### V-44: Vision finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### V-45: Vision may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### V-46: Voices should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### V-47: Voices is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### V-48: Voices has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### V-49: Voices often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### V-50: Voices is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`


## W

### W-01: Wages loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### W-02: Wages can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### W-03: Wages is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### W-04: Wages grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### W-05: Wages should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### W-06: War makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### W-07: War leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### W-08: War can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### W-09: War is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### W-10: War is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### W-11: Waste finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### W-12: Waste may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### W-13: Waste is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### W-14: Waste is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### W-15: Waste may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### W-16: Wealth often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### W-17: Wealth is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### W-18: Wealth turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### W-19: Wealth is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### W-20: Wealth can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### W-21: Weather can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### W-22: Weather is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### W-23: Weather grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### W-24: Weather should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### W-25: Weather is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### W-26: Wisdom leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### W-27: Wisdom can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### W-28: Wisdom is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### W-29: Wisdom is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### W-30: Wisdom teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### W-31: Wishes may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### W-32: Wishes is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### W-33: Wishes is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### W-34: Wishes may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### W-35: Wishes cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### W-36: Words is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### W-37: Words turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### W-38: Words is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### W-39: Words can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### W-40: Words looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### W-41: Work is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### W-42: Work grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### W-43: Work should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### W-44: Work is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### W-45: Work has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### W-46: Worry can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### W-47: Worry is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### W-48: Worry is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### W-49: Worry teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### W-50: Worry loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`


## X

### X-01: Xeniality may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### X-02: Xeniality cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### X-03: Xeniality makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### X-04: Xeniality leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### X-05: Xeniality can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### X-06: Xenocracy can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### X-07: Xenocracy looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### X-08: Xenocracy finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### X-09: Xenocracy may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### X-10: Xenocracy is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### X-11: Xenodochy is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### X-12: Xenodochy has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### X-13: Xenodochy often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### X-14: Xenodochy is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### X-15: Xenodochy turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### X-16: Xenogenesis teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### X-17: Xenogenesis loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### X-18: Xenogenesis can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### X-19: Xenogenesis is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### X-20: Xenogenesis grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### X-21: Xenografts cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### X-22: Xenografts makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### X-23: Xenografts leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### X-24: Xenografts can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### X-25: Xenografts is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### X-26: Xenoliths looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### X-27: Xenoliths finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### X-28: Xenoliths may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### X-29: Xenoliths is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### X-30: Xenoliths is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### X-31: Xenophobia has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### X-32: Xenophobia often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### X-33: Xenophobia is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### X-34: Xenophobia turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### X-35: Xenophobia is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### X-36: Xerography loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### X-37: Xerography can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### X-38: Xerography is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### X-39: Xerography grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### X-40: Xerography should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### X-41: Xylem makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### X-42: Xylem leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### X-43: Xylem can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### X-44: Xylem is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### X-45: Xylem is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### X-46: Xylophones finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### X-47: Xylophones may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### X-48: Xylophones is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### X-49: Xylophones is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### X-50: Xylophones may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`


## Y

### Y-01: Yards turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### Y-02: Yards is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### Y-03: Yards can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### Y-04: Yards looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### Y-05: Yards finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### Y-06: Yarns grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### Y-07: Yarns should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### Y-08: Yarns is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### Y-09: Yarns has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### Y-10: Yarns often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### Y-11: Yawns is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### Y-12: Yawns is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### Y-13: Yawns teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### Y-14: Yawns loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### Y-15: Yawns can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### Y-16: Yearning is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### Y-17: Yearning may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### Y-18: Yearning cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### Y-19: Yearning makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### Y-20: Yearning leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### Y-21: Years is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### Y-22: Years can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### Y-23: Years looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### Y-24: Years finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### Y-25: Years may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### Y-26: Yesterday should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### Y-27: Yesterday is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### Y-28: Yesterday has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### Y-29: Yesterday often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### Y-30: Yesterday is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### Y-31: Yesterdays is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### Y-32: Yesterdays teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### Y-33: Yesterdays loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### Y-34: Yesterdays can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### Y-35: Yesterdays is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### Y-36: Yields may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### Y-37: Yields cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### Y-38: Yields makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### Y-39: Yields leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### Y-40: Yields can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### Y-41: Yokes can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### Y-42: Yokes looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### Y-43: Yokes finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### Y-44: Yokes may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### Y-45: Yokes is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### Y-46: Youth is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### Y-47: Youth has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### Y-48: Youth often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### Y-49: Youth is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### Y-50: Youth turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`


## Z

### Z-01: Zeal can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### Z-02: Zeal is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### Z-03: Zeal grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### Z-04: Zeal should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### Z-05: Zeal is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### Z-06: Zeniths leaves footprints even when it claims to stand still.

- **Regular math:** `Impact=Change_in_state; Impact!=0 despite Claimed_motion=0`
- **Interpretation:** Consequences can occur without acknowledged action.
- **HSN:** `(H,S,N)=(0,0,1)`; `q=0+2×0+3×1=3`
- **Zero Circle:** `ZC=3 mod 9=3`

### Z-07: Zeniths can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### Z-08: Zeniths is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### Z-09: Zeniths is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### Z-10: Zeniths teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### Z-11: Zephyrs may survive the argument but not the evidence.

- **Regular math:** `Belief_posterior proportional to Belief_prior*Likelihood(evidence)`
- **Interpretation:** Evidence may overturn a rhetorically persistent belief.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### Z-12: Zephyrs is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### Z-13: Zephyrs is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### Z-14: Zephyrs may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### Z-15: Zephyrs cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### Z-16: Zeros is no substitute for knowing when to stop.

- **Regular math:** `Optimal_stop=argmax_t(Expected_benefit(t)-Expected_cost(t))`
- **Interpretation:** Good judgment includes stopping decisions.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### Z-17: Zeros turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### Z-18: Zeros is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### Z-19: Zeros can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### Z-20: Zeros looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### Z-21: Zest is seldom noticed until its absence becomes expensive.

- **Regular math:** `Notice=1 if Cost(absence)>threshold, else 0`
- **Interpretation:** Attention rises when loss exceeds a salience threshold.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### Z-22: Zest grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### Z-23: Zest should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### Z-24: Zest is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### Z-25: Zest has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### Z-26: Zigzags can open a door that force would only damage.

- **Regular math:** `Utility(cooperation)>Utility(force) when Damage(force)>Benefit(force)`
- **Interpretation:** Noncoercive action may preserve value.
- **HSN:** `(H,S,N)=(2,0,1)`; `q=2+2×0+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### Z-27: Zigzags is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### Z-28: Zigzags is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### Z-29: Zigzags teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### Z-30: Zigzags loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### Z-31: Zippers is not improved by making it louder.

- **Regular math:** `Quality_after=Quality_before if only Volume changes`
- **Interpretation:** Volume alone need not improve quality.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### Z-32: Zippers is easiest to praise when someone else pays its price.

- **Regular math:** `Private_net_benefit=Benefit-Cost_paid_by_self`
- **Interpretation:** Externalizing costs can make praise easier.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### Z-33: Zippers may begin as a whisper and end as a rule.

- **Regular math:** `Adoption(t+1)=Adoption(t)+Diffusion(t)`
- **Interpretation:** Repeated adoption can institutionalize a practice.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### Z-34: Zippers cannot repair what pride refuses to name.

- **Regular math:** `Repair=Action*Acknowledgment; Acknowledgment=0 => Repair=0`
- **Interpretation:** Acknowledgment is a necessary factor in this repair model.
- **HSN:** `(H,S,N)=(1,1,1)`; `q=1+2×1+3×1=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### Z-35: Zippers makes a poor compass when fear holds the needle.

- **Regular math:** `Decision_accuracy=Baseline_accuracy-Fear_bias`
- **Interpretation:** Fear bias may lower decision accuracy.
- **HSN:** `(H,S,N)=(1,0,1)`; `q=1+2×0+3×1=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### Z-36: Zones turns into a burden when carried only for applause.

- **Regular math:** `Net_value=Intrinsic_benefit+Recognition_benefit-Carrying_cost`
- **Interpretation:** Seeking approval alone can produce net cost.
- **HSN:** `(H,S,N)=(1,0,2)`; `q=1+2×0+3×2=7`
- **Zero Circle:** `ZC=7 mod 9=7`

### Z-37: Zones is a bridge only if someone crosses it.

- **Regular math:** `Realized_value=Potential_value*Use; Use=0 => Realized_value=0`
- **Interpretation:** A resource needs use to produce realized benefit.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### Z-38: Zones can be borrowed, but its consequences cannot.

- **Regular math:** `Responsibility_borrower=Cost_of_outcome`
- **Interpretation:** Borrowing a method does not transfer its consequences.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### Z-39: Zones looks different from the other side of a locked gate.

- **Regular math:** `Perception_A=f(context_A); Perception_B=f(context_B)`
- **Interpretation:** Different constraints can produce different perspectives.
- **HSN:** `(H,S,N)=(1,0,0)`; `q=1+2×0+3×0=1`
- **Zero Circle:** `ZC=1 mod 9=1`

### Z-40: Zones finds a shortcut that patience would never take.

- **Regular math:** `Time_shortcut<Time_deliberate; Risk_shortcut may exceed Risk_deliberate`
- **Interpretation:** Faster decisions can carry additional risk.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### Z-41: Zoology grows more convincing when nobody asks for proof.

- **Regular math:** `Perceived_confidence=Initial_confidence+Unchecked_repetition`
- **Interpretation:** Unchallenged repetition can inflate confidence without increasing evidence.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### Z-42: Zoology should be tested before it is trusted.

- **Regular math:** `Trust_after=Bayes_update(Trust_before,Evidence)`
- **Interpretation:** Evidence should inform confidence.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### Z-43: Zoology is most revealing when no reward is offered.

- **Regular math:** `Intrinsic_motive=Action_level when External_reward=0`
- **Interpretation:** Behavior without reward can reveal intrinsic motivation.
- **HSN:** `(H,S,N)=(0,1,1)`; `q=0+2×1+3×1=5`
- **Zero Circle:** `ZC=5 mod 9=5`

### Z-44: Zoology has a habit of returning in a different disguise.

- **Regular math:** `State(t+1)=Transform(State(t))`
- **Interpretation:** Recurring patterns can change appearance while persisting.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### Z-45: Zoology often arrives after the chance to use it.

- **Regular math:** `Effective_value=Value if Arrival_time<=Deadline else 0`
- **Interpretation:** Late resources can miss their opportunity window.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

### Z-46: Zooming is worth less when it must be announced.

- **Regular math:** `Net_value=Actual_value-Cost_of_signaling`
- **Interpretation:** Excessive signaling can diminish net value.
- **HSN:** `(H,S,N)=(0,0,2)`; `q=0+2×0+3×2=6`
- **Zero Circle:** `ZC=6 mod 9=6`

### Z-47: Zooming is easier to inherit than to understand.

- **Regular math:** `Acquisition_cost<Comprehension_cost`
- **Interpretation:** Receiving something can be easier than understanding it.
- **HSN:** `(H,S,N)=(0,1,0)`; `q=0+2×1+3×0=2`
- **Zero Circle:** `ZC=2 mod 9=2`

### Z-48: Zooming teaches a lesson that comfort rarely volunteers.

- **Regular math:** `Learning_gain=Information_after-Information_before`
- **Interpretation:** Adversity may provide information not gained from comfort.
- **HSN:** `(H,S,N)=(0,2,0)`; `q=0+2×2+3×0=4`
- **Zero Circle:** `ZC=4 mod 9=4`

### Z-49: Zooming loses its value when measured only in coins.

- **Regular math:** `Total_value=Monetary_value+Nonmonetary_value`
- **Interpretation:** Money alone can omit important value.
- **HSN:** `(H,S,N)=(0,1,2)`; `q=0+2×1+3×2=8`
- **Zero Circle:** `ZC=8 mod 9=8`

### Z-50: Zooming can conceal a question more important than the answer.

- **Regular math:** `V(hidden_question)>V(observed_answer)`
- **Interpretation:** Hidden information can outweigh the apparent answer.
- **HSN:** `(H,S,N)=(0,0,0)`; `q=0+2×0+3×0=0`
- **Zero Circle:** `ZC=0 mod 9=0`

