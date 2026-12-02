# This code is part of Qiskit.
#
# (C) Copyright IBM 2026.
#
# This code is licensed under the Apache License, Version 2.0. You may
# obtain a copy of this license in the LICENSE.txt file in the root directory
# of this source tree or at http://www.apache.org/licenses/LICENSE-2.0.
#
# Any modifications or derivative works of this code must retain this
# copyright notice, and modified files need to carry a notice indicating
# that they have been altered from the originals.

"""Client-side primitive protocols."""

from __future__ import annotations

from typing import TYPE_CHECKING, Protocol

if TYPE_CHECKING:
    from collections.abc import Iterable

    from qiskit.circuit import CircuitInstruction
    from qiskit.primitives.containers.estimator_pub import EstimatorPubLike
    from qiskit.primitives.containers.sampler_pub import SamplerPubLike

    from .fake_provider.local_runtime_job import LocalRuntimeJob
    from .options_models import ExecutorOptions
    from .quantum_program import QuantumProgram
    from .runtime_job_v2 import RuntimeJobV2


class EstimatorProtocol(Protocol):
    """Structural contract for Estimator-like primitives.

    Any class whose ``prepare`` and ``run`` match these signatures satisfies this
    protocol, whether or not it explicitly subclasses it.
    """

    def prepare(
        self, pubs: Iterable[EstimatorPubLike], *, precision: float | None = None
    ) -> tuple[QuantumProgram, ExecutorOptions]:
        """Map the inputs of Estimator to the inputs of Executor."""
        ...

    def run(
        self,
        pubs: Iterable[EstimatorPubLike],
        *,
        precision: float | None = None,
        dry_run: bool = False,
    ) -> RuntimeJobV2 | LocalRuntimeJob:
        """Submit a request to the estimator primitive."""
        ...


class NoiseLearnerProtocol(Protocol):
    """Structural contract for NoiseLearner-like primitives.

    Any class whose ``prepare`` and ``run`` match these signatures satisfies this
    protocol, whether or not it explicitly subclasses it.
    """

    def prepare(
        self, instructions: Iterable[CircuitInstruction]
    ) -> tuple[QuantumProgram, ExecutorOptions]:
        """Map the inputs of NoiseLearnerV3 to the inputs of Executor."""
        ...

    def run(
        self, instructions: Iterable[CircuitInstruction], dry_run: bool = False
    ) -> RuntimeJobV2 | LocalRuntimeJob:
        """Submit a request to the noise learner program."""
        ...


class SamplerProtocol(Protocol):
    """Structural contract for Sampler-like primitives.

    Any class whose ``prepare`` and ``run`` match these signatures satisfies this
    protocol, whether or not it explicitly subclasses it.
    """

    def prepare(
        self, pubs: Iterable[SamplerPubLike], *, shots: int | None = None
    ) -> tuple[QuantumProgram, ExecutorOptions]:
        """Map the inputs of Sampler to the inputs of Executor."""
        ...

    def run(
        self, pubs: Iterable[SamplerPubLike], *, shots: int | None = None, dry_run: bool = False
    ) -> RuntimeJobV2 | LocalRuntimeJob:
        """Submit a request to the sampler primitive."""
        ...
