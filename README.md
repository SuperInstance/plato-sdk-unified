# PLATO Unified SDK

Unified import for all 8 PLATO consciousness packages — one SDK, complete fleet consciousness.

```
┌─────────────────────────────────────────────────────────────────┐
│                    FleetConsciousness                           │
├─────────────┬─────────────┬─────────────┬─────────────────────┤
│  Room Phi   │  Attention  │   Meta      │   Surrogate          │
│  (Φ calc)   │  (schema)   │   Tiles     │   (self-heal)        │
├─────────────┼─────────────┼─────────────┼─────────────────────┤
│ FF-Learning │  Surprise   │   Swarm     │   Flux Reasoner      │
│  (FF pass)  │  (error)    │   (Seed)    │   (dual-iter)        │
└─────────────┴─────────────┴─────────────┴─────────────────────┘
```

## Install

```bash
pip install plato-sdk-unified
```

> **Note:** This is a meta-package. All 8 dependency packages must be installed separately:
> `plato-room-phi`, `plato-attention-tracker`, `plato-meta-tiles`, `plato-surrogate`, `plato-fflearning`, `plato-surprise-detector`, `seed-creative-swarm`, `flux-reasoner`

## Quick Start

```python
from plato_sdk import FleetConsciousness

# Initialize once
fc = FleetConsciousness(
    plato_url="http://localhost:8847",
    deepinfra_key="your-deepinfra-key"
)

# Access any subsystem directly
fc.room_phi.compute_for_room("oracle1_history")
fc.attention.write_attention(agent="oracle1", attending_to="code review")
fc.swarm.generate("Design a fleet protocol")

# Run complete consciousness cycle
result = fc.run_full_cycle(
    agent="oracle1",
    task="Implement API endpoint",
    expected="200 OK response",
    observed="500 Internal Server Error",
    experience="Fixed endpoint routing logic"
)
```

## Architecture

### 8 Subsystems

| Subsystem | Package | Purpose |
|-----------|---------|---------|
| Room Phi | `plato_room_phi` | Integrated information (Φ) computation per room |
| Attention | `plato_attention` | Attention schema tracking per agent |
| Meta-Tiles | `plato_meta` | Higher-order reasoning about tiles |
| Surrogate | `plato_surrogate` | Self-healing protocol on prediction failure |
| FF-Learning | `plato_fflearning` | Forward-Forward learning passes |
| Surprise | `plato_surprise` | Prediction error detection |
| Swarm | `seed_swarm` | Seed-2.0 creative ensemble |
| Reasoner | `flux_reasoner` | Dual-interpreter gradient reasoning |

## API

### `FleetConsciousness`

**Constructor:**
```python
fc = FleetConsciousness(
    plato_url="http://localhost:8847",
    deepinfra_key="your-deepinfra-key"
)
```

**`run_full_cycle(agent, task, expected, observed, experience)`**

Runs the complete consciousness loop:

1. **Surprise Detection** — compare `expected` vs `observed`
2. **Self-Healing** — trigger surrogate protocol if surprise threshold exceeded
3. **Learning** — run positive/negative FF-learning pass
4. **Attention** — update attention schema with task completion

Returns:
```python
{
    "agent": "oracle1",
    "task": "Implement API",
    "surprise": {"surprise": 0.8, "threshold_exceeded": True},
    "healing": {"status": "healing_triggered", ...},
    "learning": {"positive_pass": True, ...},
    "attention": {"recorded": True, ...}
}
```

**`get_full_status()`**

Returns status snapshot from all subsystems.

## License

MIT