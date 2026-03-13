from django.http import JsonResponse
from django.shortcuts import render
from .models import Vote
from .blockchain import Blockchain

# SINGLE blockchain instance
blockchain = Blockchain()


# Home Page
def home(request):
    return render(request, "voting/index.html")


# Cast Vote
def cast_vote(request):

    if request.method == "POST":

        voter_id = request.POST.get("voter")
        candidate = request.POST.get("candidate")

        if not voter_id or not candidate:
            return JsonResponse({"message": "Voter ID and Candidate are required"})

        if Vote.objects.filter(voter_id=voter_id).exists():
            return JsonResponse({"message": "You already voted"})

        Vote.objects.create(
            voter_id=voter_id,
            candidate=candidate
        )

        # add vote to blockchain
        blockchain.add_vote(voter_id, candidate)

        return JsonResponse({
            "message": "Vote recorded successfully",
            "next_block": blockchain.last_block['index'] + 1
        })

    return JsonResponse({"message": "Use POST method to vote"})


# Mine Block
def mine_block(request):

    previous_hash = blockchain.last_block['hash']
    block = blockchain.create_block(previous_hash)

    return JsonResponse({
        "message": "Block mined successfully",
        "block": block
    })


# View Blockchain JSON
def get_chain(request):

    return JsonResponse({
        "chain": blockchain.chain,
        "length": len(blockchain.chain)
    })


# Blockchain Explorer Page
def blockchain_view(request):

    return render(request, "voting/blockchain.html", {
        "chain": blockchain.chain
    })


# Validate Blockchain
def validate_chain(request):

    valid = blockchain.is_chain_valid()

    return JsonResponse({
        "valid": valid
    })


# Voting Results
def results(request):

    votes = Vote.objects.all()
    result = {}

    for vote in votes:
        if vote.candidate in result:
            result[vote.candidate] += 1
        else:
            result[vote.candidate] = 1

    return render(request, "voting/results.html", {"results": result})
def vote_results(request):

    results = {}

    for block in blockchain.chain:

        votes = block.get("votes", [])

        for vote in votes:

            if "→" in vote:

                candidate = vote.split("→")[1].strip()

                results[candidate] = results.get(candidate, 0) + 1

    print("DEBUG RESULTS:", results)

    return render(request, "results.html", {"results": results})
def explorer(request):

    blocks = blockchain.chain[::-1]   # reverse order (latest block first)

    return render(request, "explorer.html", {"blocks": blocks})

from django.shortcuts import render
from .blockchain import Blockchain

# initialize blockchain
blockchain = Blockchain()
def verify_chain(request):

    verification = []

    chain = blockchain.chain

    for i in range(len(chain)):

        if i == 0:
            verification.append({
                "index": chain[i]["index"],
                "status": "Genesis Block (Valid)"
            })
        else:

            previous_block = chain[i-1]
            current_block = chain[i]

            if current_block["previous_hash"] == previous_block["hash"]:
                status = "Valid"
            else:
                status = "Tampered"

            verification.append({
                "index": current_block["index"],
                "status": status
            })

    return render(request, "verify.html", {"verification": verification})


def blockchain_dashboard(request):

    total_votes = sum(len(block["votes"]) for block in blockchain.chain)

    context = {
        "is_valid": blockchain.is_chain_valid(),
        "total_blocks": len(blockchain.chain),
        "total_votes": total_votes,
        "pending_votes": len(blockchain.pending_votes),
        "last_block": blockchain.last_block
    }

    return render(request, "dashboard.html", context)