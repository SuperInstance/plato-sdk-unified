"""
PLATO Unified SDK — All consciousness packages in one import

Usage:
    from plato_sdk import FleetConsciousness
    
    # Initialize once
    fc = FleetConsciousness(plato_url="http://localhost:8847")
    
    # Access all subsystems
    fc.room_phi.compute_for_room("oracle1_history")
    fc.attention.write_attention(agent="oracle1", attending_to="...")
    fc.meta.write_meta_tile(about_tile_id="...", question="...", answer="...")
    fc.surrogate.self_heal(agent="kimi-cli", event="...", expected="...", observed="...")
    fc.fflearning.positive_pass(agent="oracle1", experience="...")
    fc.surprise.report_outcome(agent="oracle1", expected="...", observed="...")
    fc.dashboard.get_fleet_status()
    fc.swarm.generate("Design a fleet protocol")
    fc.reasoner.reason_with_iterations("Should we use async actors?")
"""

from plato_room_phi import RoomPhi
from plato_attention import AttentionTracker
from plato_meta import MetaTileEngine
from plato_surrogate import SurrogateProtocol
from plato_fflearning import ForwardForwardLearner
from plato_surprise import SurpriseDetector
from seed_swarm import CreativeSwarm
from flux_reasoner import FluxReasoner


class FleetConsciousness:
    """
    Unified SDK for all PLATO consciousness packages.
    
    Provides a single import point for all 8 subsystems:
    - Room Phi (integrated information)
    - Attention Tracker (attention schema)
    - Meta-Tiles (higher-order reasoning)
    - Surrogate (self-healing protocol)
    - FF-Learning (Forward-Forward learning)
    - Surprise Detector (prediction error tracking)
    - Creative Swarm (Seed ensemble)
    - Flux Reasoner (dual-interpreter gradient reasoning)
    """
    
    def __init__(
        self,
        plato_url: str = "http://localhost:8847",
        deepinfra_key: str = "RhZPtvuy4cXzu02LbBSffbXeqs5Yf2IZ"
    ):
        self.plato_url = plato_url
        self.deepinfra_key = deepinfra_key
        
        # Initialize all subsystems
        self.room_phi = RoomPhi(plato_url)
        self.attention = AttentionTracker(plato_url)
        self.meta = MetaTileEngine(plato_url)
        self.surrogate = SurrogateProtocol(plato_url)
        self.fflearning = ForwardForwardLearner(plato_url)
        self.surprise = SurpriseDetector(plato_url)
        self.swarm = CreativeSwarm(deepinfra_key)
        self.reasoner = FluxReasoner(deepinfra_key)
    
    def get_full_status(self) -> dict:
        """Get complete status from all subsystems."""
        return {
            "dashboard": self.dashboard.get_fleet_status() if hasattr(self, 'dashboard') else {},
            "room_phi": self.room_phi.compute_for_room("oracle1_history"),
            "attention": self.attention.get_attention_summary(),
            "meta": self.meta.get_meta_level_summary(),
            "learning": self.fflearning.get_fleet_learning_state(),
            "surprise": self.surprise.get_fleet_surprise(),
        }
    
    def run_full_cycle(
        self,
        agent: str,
        task: str,
        expected: str,
        observed: str,
        experience: str
    ) -> dict:
        """
        Run a complete consciousness cycle for an agent:
        1. Report outcome + compute surprise
        2. If high surprise, trigger self-healing
        3. Run positive/negative pass
        4. Update attention
        """
        # Step 1: Surprise detection
        surprise_result = self.surprise.report_outcome(
            agent=agent,
            expected=expected,
            observed=observed
        )
        
        # Step 2: Self-healing if needed
        healing_result = None
        if surprise_result.get("threshold_exceeded"):
            healing_result = self.surrogate.self_heal(
                agent=agent,
                event=task,
                expected=expected,
                observed=observed
            )
        
        # Step 3: Learning
        learning_result = self.fflearning.run_learning_cycle(
            agent=agent,
            real_outcome=(surprise_result.get("surprise", 1.0) < 0.5),
            experience=experience
        )
        
        # Step 4: Attention update
        attention_result = self.attention.write_attention(
            agent=agent,
            attending_to=task,
            reason=f"Completed cycle: surprise={surprise_result.get('surprise', 0):.2f}",
            duration="complete cycle"
        )
        
        return {
            "agent": agent,
            "task": task,
            "surprise": surprise_result,
            "healing": healing_result,
            "learning": learning_result,
            "attention": attention_result
        }