# Simple and Separate

Favor small, obvious modules over clever abstractions or flag-heavy shared code.

- When two flows have different shapes (for example, car vs. RV posting forms), give each its own clean file instead of stacking conditionals inside one shared file.
- Subtract dead or duplicate code before adding new layers.
- Do not introduce an abstraction unless it removes real duplication or complexity right now.
