from app.services.agent import agent

def test_basic_query():
    query = "What is this system?"
    response = agent(query)

    assert isinstance(response, str)
    assert len(response) > 0


def test_email_tool():
    query = "Write an email to client about project update"
    response = agent(query)

    assert "Subject" in response


def test_empty_query():
    response = agent("")
    assert isinstance(response, str)