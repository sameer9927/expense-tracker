from unittest.mock import MagicMock, patch

# Prevent the real MySQL connection during app import.
with patch("pymysql.connect") as mock_connect:
    mock_connection = MagicMock()
    mock_connect.return_value = mock_connection

    import app


def test_home_page():
    mock_connection = MagicMock()
    mock_cursor = mock_connection.cursor.return_value.__enter__.return_value
    mock_cursor.fetchall.return_value = []

    with patch("app.get_db_connection", return_value=mock_connection), \
         patch("app.get_monthly_total", return_value=(0, "Test")):

        with app.app.test_client() as client:
            response = client.get("/")

    assert response.status_code == 200