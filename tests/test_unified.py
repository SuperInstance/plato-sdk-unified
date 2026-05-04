"""Tests for PLATO Unified SDK."""

import pytest


def test_fleet_consciousness_import():
    """Verify FleetConsciousness can be imported."""
    from plato_sdk import FleetConsciousness
    assert FleetConsciousness is not None


def test_fleet_consciousness_init():
    """Verify all subsystems initialize without error (dry-run)."""
    from plato_sdk import FleetConsciousness
    
    # Initialize with placeholder URLs/keys
    # Actual HTTP calls would fail without real services, but __init__ should not raise
    fc = FleetConsciousness(
        plato_url="http://localhost:8847",
        deepinfra_key="test-key"
    )
    
    # Verify all subsystems are present
    assert hasattr(fc, "room_phi")
    assert hasattr(fc, "attention")
    assert hasattr(fc, "meta")
    assert hasattr(fc, "surrogate")
    assert hasattr(fc, "fflearning")
    assert hasattr(fc, "surprise")
    assert hasattr(fc, "swarm")
    assert hasattr(fc, "reasoner")


def test_get_full_status_returns_dict():
    """Verify get_full_status returns a dictionary."""
    from plato_sdk import FleetConsciousness
    
    fc = FleetConsciousness(
        plato_url="http://localhost:8847",
        deepinfra_key="test-key"
    )
    
    status = fc.get_full_status()
    assert isinstance(status, dict)
    # Keys for subsystems
    assert "room_phi" in status
    assert "attention" in status
    assert "meta" in status
    assert "learning" in status
    assert "surprise" in status