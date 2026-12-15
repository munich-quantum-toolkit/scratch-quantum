# Quantum Computing Extension for Scratch

As quantum circuits grow beyond small toy examples, preparing them for execution on real hardware becomes increasingly complex.
Design automation methods take over this work: compilation adapts circuits to a specific device, resource estimation evaluates their cost, and verification checks their correctness.
For newcomers, however, these concepts come with a steep learning curve, especially when quantum circuits are introduced through textual programming languages.

Scratch for Quantum Computing lowers this barrier.
It adds a Quantum extension to Scratch, a widely used block-based programming environment, so that quantum circuits can be built from blocks, combined with classical program logic, and analyzed with design automation techniques directly in the browser.
The extension includes a statevector simulator and a resource estimator, and it exports circuits to the MQT compiler toolchain.
It is developed by the Chair for Design Automation at the Technical University of Munich as part of the [Munich Quantum Toolkit (MQT)](https://mqt.readthedocs.io).

```{button-link} https://munich-quantum-toolkit.github.io/scratch-quantum/
:color: primary
:shadow:

Open the editor
```

A quantum circuit is a script of blocks.
The following script creates two qubits and entangles them:

```{scratchblocks}
Quantum Circuit :: hat extension
create quantum register [q] with (2) qubits :: extension
apply [H v] gate to (qubit (0) of register [q] :: extension) :: extension
controlled on (qubit (0) of register [q] :: extension) {
apply [X v] gate to (qubit (1) of register [q] :: extension) :: extension
} :: extension
say <measure (qubit (0) of register [q] :: extension) :: extension>
```

## Circuits in Scratch programs

Textual representations such as OpenQASM or MLIR make design automation methods hard to follow for newcomers, and graphical circuit editors are only loosely connected to these methods.
In the extension, a circuit is shown as blocks that can be inspected and changed directly {cite:p}`qce_2026_01`.

Quantum circuits are part of ordinary Scratch programs.
Loops, conditionals and variables work around and inside a circuit, so a repeated step is a `repeat` block instead of a long circuit that is unrolled by hand.
The following script prepares a GHZ state on four qubits.
Create a variable `i` first; this counter variable selects the target of each controlled X gate, so a larger GHZ state only needs a larger register and more repetitions:

```{scratchblocks}
Quantum Circuit :: hat extension
create quantum register [q] with (4) qubits :: extension
apply [H v] gate to (qubit (0) of register [q] :: extension) :: extension
set [i v] to (0)
repeat (3)
controlled on (qubit (0) of register [q] :: extension) {
apply [X v] gate to (qubit ((i) + (1)) of register [q] :: extension) :: extension
} :: extension
change [i v] by (1)
end
say <measure (qubits of register [q] :: extension) :: extension>
```

Simulation and resource estimation run in the same editor, and you switch between them by exchanging a single block.
The {doc}`MLIR export <mlir-export>` writes the circuits to a file that the MQT compiler toolchain can process further.

## Where to start

We recommend that you start with the {doc}`quickstart` if you are new to the extension and want to build your first circuits.
If you teach quantum computing, have a look at the {doc}`exercises <exercises/index>` that you can use in your classroom.
If you are interested in research, read about the {doc}`resource estimation <resource-estimation>` and the {doc}`MLIR export <mlir-export>`.
If you teach or research quantum design automation, the guide {doc}`design-automation` walks through compilation, resource estimation, and verification on one circuit.
If you want to change the extension or run the editor yourself, read the {doc}`development guide <development>`.

If you are interested in the background of the extension, have a look at the publications in the {doc}`publication list <references>`.
If you are having trouble using the extension, please let us know on our {doc}`support page <support>`.

## Citation

```{include} _citation.md

```

The {doc}`references` page lists further publications, including the MQT Handbook.

```{toctree}
:hidden:

self
```

```{toctree}
:caption: Getting Started
:hidden:
:maxdepth: 1

quickstart
quantum-basics
design-automation
```

```{toctree}
:caption: Exercises
:hidden:
:maxdepth: 2

exercises/index
```

```{toctree}
:caption: Reference
:hidden:
:maxdepth: 1

blocks
qubit-expressions
simulation
resource-estimation
mlir-export
```

```{toctree}
:caption: Developers
:hidden:
:maxdepth: 1

development
architecture
contributing
ai_usage
```

```{toctree}
:caption: About
:hidden:
:maxdepth: 1

references
support
credits
```

## Contributors and Supporters

The _[Munich Quantum Toolkit (MQT)](https://mqt.readthedocs.io)_ is developed by the [Chair for Design Automation](https://www.cda.cit.tum.de/) at the [Technical University of Munich](https://www.tum.de/) and supported by the [Munich Quantum Software Company (MQSC)](https://munichquantum.software).
Among others, it is part of the [Munich Quantum Software Stack (MQSS)](https://www.munich-quantum-valley.de/research/research-areas/mqss) ecosystem, which is being developed as part of the [Munich Quantum Valley (MQV)](https://www.munich-quantum-valley.de) initiative.

<div style="margin-top: 0.5em">
<div class="only-light" align="center">
  <img src="https://raw.githubusercontent.com/munich-quantum-toolkit/.github/refs/heads/main/docs/_static/mqt-logo-banner-light.svg" width="90%" alt="MQT Banner">
</div>
<div class="only-dark" align="center">
  <img src="https://raw.githubusercontent.com/munich-quantum-toolkit/.github/refs/heads/main/docs/_static/mqt-logo-banner-dark.svg" width="90%" alt="MQT Banner">
</div>
</div>

Thank you to all the contributors who have helped make the quantum computing extension for Scratch a reality!

<p align="center">
<a href="https://github.com/munich-quantum-toolkit/scratch-quantum/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=munich-quantum-toolkit/scratch-quantum" />
</a>
</p>

The MQT will remain free, open-source, and permissively licensed—now and in the future.
We are firmly committed to keeping it open and actively maintained for the quantum computing community.

To support this endeavor, please consider:

- Starring and sharing our repositories: [https://github.com/munich-quantum-toolkit](https://github.com/munich-quantum-toolkit)
- Contributing code, documentation, tests, or examples via issues and pull requests
- Citing the MQT in your publications (see {doc}`References <references>`)
- Using the MQT in research and teaching, and sharing feedback and use cases
- Sponsoring us on GitHub: [https://github.com/sponsors/munich-quantum-toolkit](https://github.com/sponsors/munich-quantum-toolkit)

<p align="center">
<iframe src="https://github.com/sponsors/munich-quantum-toolkit/button" title="Sponsor munich-quantum-toolkit" height="32" width="114" style="border: 0; border-radius: 6px;"></iframe>
</p>
