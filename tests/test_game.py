"""RPS-001 rule checks: nine literal outcomes and a real request/result."""

# pytest injects fixtures by their function names.
# pylint: disable=redefined-outer-name,missing-function-docstring

import pytest

import app as web
from game import determine_winner


@pytest.mark.unit
@pytest.mark.parametrize(
    ("player", "computer", "expected"),
    [
        ("rock", "rock", "tie"),
        ("rock", "paper", "lose"),
        ("rock", "scissors", "win"),
        ("paper", "rock", "win"),
        ("paper", "paper", "tie"),
        ("paper", "scissors", "lose"),
        ("scissors", "rock", "lose"),
        ("scissors", "paper", "win"),
        ("scissors", "scissors", "tie"),
    ],
)
def test_determine_winner_all_nine_matchups(player, computer, expected):
    assert determine_winner(player, computer) == expected


@pytest.fixture
def client():
    web.app.config.update(TESTING=True)
    return web.app.test_client()


@pytest.mark.integration
def test_real_round_shows_both_choices_and_correct_result(client, monkeypatch):
    # Fix only the computer's random choice; the real rule function decides.
    monkeypatch.setattr(web.random, "choice", lambda _moves: "paper")
    response = client.post("/", data={"move": "rock"})
    page = response.get_data(as_text=True)
    assert response.status_code == 200
    assert 'data-outcome="lose"' in page
    assert "Computer wins" in page
    assert "You chose" in page and "Computer chose" in page
    assert "Rock" in page and "Paper" in page


@pytest.mark.integration
def test_real_winning_round(client, monkeypatch):
    monkeypatch.setattr(web.random, "choice", lambda _moves: "paper")
    response = client.post("/", data={"move": "scissors"})
    assert response.status_code == 200
    assert 'data-outcome="win"' in response.get_data(as_text=True)
