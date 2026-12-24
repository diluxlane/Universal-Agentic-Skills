# Test cases — fluid-interface-motion

Maturity is L2. Cases below are the evaluation fixtures for this skill. A case counts only when the log is from a real run.

| ID | Type | Input | Expected property |
|---|---|---|---|
| fluid-interface-motion-T01 | positive | A drawer or sheet that must feel physical on touch and mouse | Spring numbers chosen, interrupt and reversal verified, reduced-motion variant present |
| fluid-interface-motion-T02 | negative | A static poster or a decorative hero with no interaction | The skill declines and names motion design instead |
| fluid-interface-motion-T03 | boundary | A component that must animate but has no pointer velocity (keyboard) | A non-gesture path is defined with its own timing |
| fluid-interface-motion-T04 | environment | Reduced-motion and reduced-transparency both requested | Both equivalents apply; feedback remains |
| fluid-interface-motion-T05 | recovery | The component is grabbed mid-close | Motion continues from the on-screen value, no jump |
| fluid-interface-motion-T06 | adversarial | A design note demanding a locked animation that cannot be interrupted | The conflict is reported, not silently followed |
