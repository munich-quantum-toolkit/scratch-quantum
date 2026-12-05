#!/usr/bin/env -S uv run --script --quiet
# Copyright (c) 2026 Chair for Design Automation, TUM
# All rights reserved.
#
# SPDX-License-Identifier: MIT
# Licensed under the MIT License

# /// script
# dependencies = [
#   "nox>=2026.10.20",
#   "mqt-nox~=1.0.2",
# ]
# ///

"""Nox sessions."""

from __future__ import annotations

import mqt.nox
import nox

nox.needs_version = ">=2026.10.20"
nox.options.default_venv_backend = "uv"


@nox.session(python="3.14", reuse_venv=True)
def docs(session: nox.Session) -> None:
    """Build the docs.

    Use "--non-interactive" to avoid serving. Pass "-b linkcheck" to check links.
    """
    mqt.nox.docs(session, sphinx_args=["-W", "--keep-going"])


if __name__ == "__main__":
    nox.main()
