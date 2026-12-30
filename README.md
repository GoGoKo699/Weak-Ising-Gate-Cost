# How many Bell pairs buy a layer of weak gates?

Alice and Bob hold a long row of paired qubits. Each pair needs a tiny ZZ rotation, with coefficient $`1/n`$ in the exponent for a row of length $`n`$. Exact implementation costs one Bell pair per position. Allowing a small error for the **entire channel** changes the scaling.

With free classical communication and unrestricted local operations, a stock of order $`\log(1/\epsilon)`$ Bell pairs is necessary and sufficient for half-diamond error $`\epsilon`$ when $`n\ge1/\epsilon`$ and the error is small. This budget holds on every branch. The channel includes all measurement outcomes and internal coin flips.

The idea is to sample a list of product gates classically, then select among those gates in superposition. Only the address needs remote control. The converse encodes many local qubits into each logical spin to expose the cost of a small error. The proof also covers the crossover to shorter rows.

## Further reading and checks

Read the [proof and references](science/result.md) or follow the [30 learning milestones](learning/README.md). The [verification script](verification/check.py) runs with `python3 verification/check.py`.

[Sources and connections](references/README.md) · [How to check the calculation](verification/README.md)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
