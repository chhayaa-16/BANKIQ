"""Tests for the spine generator module (generator/spine.py)."""

import polars as pl
from config.constants import CUSTOMER_ID_START
from config.personas import PERSONA_CONFIGS, Persona
from config.events import UNCONDITIONAL_EVENTS, HiddenEvent
from config.simulation import SimulationConfig
from generator.spine import generate_spine


def test_spine_generation_counts_and_types():
    """Verify customer counts, unique IDs, and column types in generated spine."""
    config = SimulationConfig(n_customers=120, sim_months=12, seed=123)
    spine = generate_spine(config)

    # Verify simulation_state structure
    state = spine.simulation_state
    assert len(state) == 120
    assert state.columns == [
        "customer_id",
        "persona",
        "low_sensitivity_segment",
        "churn_month",
        "churned_flag",
        "churn_reason",
        "active_months_generated",
    ]

    # Verify Customer IDs are unique and sequential
    assert state["customer_id"].is_unique().all()
    assert state["customer_id"].min() == CUSTOMER_ID_START
    assert state["customer_id"].max() == CUSTOMER_ID_START + 119

    # Verify column types
    assert state["customer_id"].dtype == pl.Int64
    assert state["persona"].dtype == pl.String
    assert state["low_sensitivity_segment"].dtype == pl.Boolean
    assert state["churn_month"].dtype == pl.Date
    assert state["churned_flag"].dtype == pl.Boolean
    assert state["churn_reason"].dtype == pl.String
    assert state["active_months_generated"].dtype == pl.Int32


def test_persona_distribution_and_low_sensitivity():
    """Verify persona distribution and persona-specific low-sensitivity shares."""
    config = SimulationConfig(n_customers=600, sim_months=12, seed=42)
    spine = generate_spine(config)

    state = spine.simulation_state

    # Verify that all 6 personas are assigned and counts are balanced
    persona_counts = state["persona"].value_counts()
    assert len(persona_counts) == 6

    for count_row in persona_counts.iter_rows():
        assert 60 <= count_row[1] <= 140

    # Verify low-sensitivity flags against persona-specific expected shares
    for persona in Persona:
        persona_rows = state.filter(pl.col("persona") == persona.value)

        observed_share = (
            persona_rows["low_sensitivity_segment"].sum()
            / len(persona_rows)
        )

        expected_share = PERSONA_CONFIGS[persona].low_sensitivity_share

        # Allow statistical variation around the configured probability
        tolerance = 0.12
        assert abs(observed_share - expected_share) <= tolerance

def test_event_scheduling_mutual_exclusions():
    """Verify that scheduled events satisfy mutual exclusion rules (salary, expense)."""
    config = SimulationConfig(n_customers=1000, sim_months=24, seed=999)
    spine = generate_spine(config)
    events = spine.scheduled_events

    # Group by customer_id and event_month to detect collisions
    collisions = (
        events.group_by(["customer_id", "event_month"])
        .agg(pl.col("event_type"))
        .filter(pl.col("event_type").list.len() > 1)
    )

    # Inspect overlapping lists
    for row in collisions.iter_rows():
        event_list = row[2]
        # Salary category rule: job change and delay are mutually exclusive
        assert not (
            HiddenEvent.SALARY_JOB_CHANGE.value in event_list
            and HiddenEvent.SALARY_DELAY.value in event_list
        )

        # Expense category rule: home purchase and large life expense are mutually exclusive
        assert not (
            HiddenEvent.HOME_PURCHASE.value in event_list
            and HiddenEvent.LARGE_LIFE_EXPENSE.value in event_list
        )


def test_spine_determinism_and_reproducibility():
    """Verify that identical seed yields identical results, and different seeds differ."""
    config1 = SimulationConfig(n_customers=100, sim_months=12, seed=42)
    config2 = SimulationConfig(n_customers=100, sim_months=12, seed=42)
    config3 = SimulationConfig(n_customers=100, sim_months=12, seed=99)

    spine1 = generate_spine(config1)
    spine2 = generate_spine(config2)
    spine3 = generate_spine(config3)

    # Identical seeds
    assert spine1.simulation_state.equals(spine2.simulation_state)
    assert spine1.scheduled_events.equals(spine2.scheduled_events)

    # Different seeds
    assert not spine1.simulation_state.equals(spine3.simulation_state)
