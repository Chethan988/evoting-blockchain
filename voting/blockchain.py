import hashlib
import json
import time


class Blockchain:

    def __init__(self):
        self.chain = []
        self.pending_votes = []

        # create genesis block
        self.create_block(previous_hash="1")

    @property
    def last_block(self):
        return self.chain[-1]

    # -----------------------------
    # Add vote (ANONYMOUS HASH)
    # -----------------------------
    def add_vote(self, voter_id, candidate):

        vote_string = f"{voter_id}:{candidate}"
        vote_hash = hashlib.sha256(vote_string.encode()).hexdigest()

        self.pending_votes.append(vote_hash)

    # -----------------------------
    # Check if voter already voted
    # -----------------------------
    def has_voted(self, voter_id):

        voter_prefix = hashlib.sha256(str(voter_id).encode()).hexdigest()[:8]

        # check mined blocks
        for block in self.chain:
            for vote in block["votes"]:
                if vote.startswith(voter_prefix):
                    return True

        # check pending votes
        for vote in self.pending_votes:
            if vote.startswith(voter_prefix):
                return True

        return False

    # -----------------------------
    # Create block
    # -----------------------------
    def create_block(self, previous_hash):

        block = {
            "index": len(self.chain) + 1,
            "timestamp": time.time(),
            "votes": self.pending_votes,
            "previous_hash": previous_hash
        }

        block["hash"] = self.hash(block)

        self.chain.append(block)

        # clear pending votes
        self.pending_votes = []

        return block

    # -----------------------------
    # Hash block
    # -----------------------------
    def hash(self, block):

        encoded_block = json.dumps(block, sort_keys=True).encode()
        return hashlib.sha256(encoded_block).hexdigest()

    # -----------------------------
    # Validate blockchain
    # -----------------------------
    def is_chain_valid(self):

        for i in range(1, len(self.chain)):

            previous_block = self.chain[i - 1]
            current_block = self.chain[i]

            if current_block["previous_hash"] != previous_block["hash"]:
                return False

        return True