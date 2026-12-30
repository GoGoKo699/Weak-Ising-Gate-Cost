# What is paid on the most expensive branch?

[Project](../README.md) · [Argument](../science/result.md) · [Examples](../verification/README.md)

## Reading bridge

Start with John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), 2018, chapters 3 and 6.

A weak interaction can have full operator Schmidt rank while producing little entanglement on one input. An exact protocol must account for the entire rank. For approximation, compare the channel on a reference system and count pairs on every possible branch.

The first 8 steps establish the objects needed to ask **what is paid on the most expensive branch?** The remaining 22 develop the argument for **how much can approximation reduce the rank cost?** Each step uses the preceding conclusions. The last step tests where the result applies.

## Foundations

Use the reading above and the [problem statement](../README.md).

**M01** · Specify the paired ZZ layer and fix the exponent convention.

**M02** · Define a hard initial Bell stock and identify the free local operations.

**M03** · Relate tests on one input to half-diamond channel error.

**M04** · Implement coherent copying of a control label with Bell pairs.

**M05** · Erase the remote copy and correct the phase record.

**M06** · Use each physical pair as a remote controlled gate.

**M07** · Derive the product-input Schmidt rank obstruction for LOCC.

**M08** · Turn a bounded Schmidt number into a projector overlap inequality.

## How much can approximation reduce the rank cost?

Follow the [construction and proof](../science/result.md), then compare the [finite check](../verification/check.py).

**M09** · Compute the exact cost on the all-plus input.

**M10** · Split the target into two equal rotations and expand one by subsets.

**M11** · Bound the absolute coefficient sum independently of the number of pairs.

**M12** · Sample a phased product term with opposite identity padding.

**M13** · Generate the subset by independent bit tests on the subset branch.

**M14** · Prepare an index over a shared random list.

**M15** · Implement coherent selection and count classical storage and messages.

**M16** · Identify the selected unitary’s zero-index block.

**M17** · Expand the two reflections in one amplification step.

**M18** · Factor distinct ordered triples and bound the repeated-index correction.

**M19** · Separate the mean Kraus operator from its positive fluctuation term.

**M20** · Bound trace error in the presence of a reference.

**M21** · Compose independent halves and choose the power-of-two list size.

**M22** · Budget the precision of local sampling probabilities.

**M23** · Compute the small tail on the ungrouped all-plus input.

**M24** · Construct a product of local repetition-code blocks.

**M25** · Read off the effective logical angles after grouping.

**M26** · Count missed singleton weights to force a logarithmic supply.

**M27** · Truncate the subset expansion with a factorial tail bound.

**M28** · Translate the subset count into a deterministic address length.

**M29** · Count all Schmidt weights above tolerance for the crossover converse.

**M30** · Reproduce the finite index evolution and contrast stock with expected consumption.

**Application.** Track the two signs of a remote rotation. Bound the number of likely stock words after a random sequence of corrections. [Check the argument](../science/mixed-catalyst.md).

[Return to the result](../README.md)

## Returning a mixed catalyst after weak gates

Read John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), Cambridge, 2018, Chapters 3 and 6. Track the two signs of a remote rotation. Bound the number of likely stock words after a random sequence of corrections. Then follow the [joint argument](../science/mixed-catalyst.md).
