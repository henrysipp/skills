---
name: principle-native-first
description: Use when choosing between platform features, existing project tools and a new dependency, custom implementation or module.
---

# Native First

Find the closest working example in the repo. Check whether an existing primitive or platform API covers the essential behavior. For UI, include default navigation, gestures, accessibility and appearance in the comparison.

For example, try the system back button before rebuilding navigation chrome. If a custom interaction requires replacing it, check that swipe-back and accessibility still work.

Use judgment. A dependency can be simpler than maintaining a partial implementation. A module can make ownership clearer. Explain the concrete limitation, what the addition buys and the cost it introduces. Include that tradeoff in the proposal when known. No separate approval round is needed solely for a new dependency or module.
