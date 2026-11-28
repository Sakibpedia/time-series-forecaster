"""Tests for Time Series Forecaster.

Copyright (c) 2026 S M Nazmuz Sakib <sakibpedia@gmail.com>
SPDX-License-Identifier: MIT
"""

from time_series_forecaster.core import ai_insight, analyze

SAMPLE = {'series': [10, 12, 11, 14, 15, 17], 'horizon': 3}


def test_analyze_returns_a_dictionary():
    result = analyze(SAMPLE)
    assert isinstance(result, dict)
    assert result


def test_insight_is_readable():
    result = analyze(SAMPLE)
    insight = ai_insight(result)
    assert "AI analyst" in insight
    assert len(insight) > 20
