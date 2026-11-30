from unittest.mock import MagicMock

import pandas as pd

from src import load


def test_load_data(monkeypatch, tmp_path):

    # Create temporary input and output files
    input_file = tmp_path / "world_bank_data.csv"
    output_file = tmp_path / "economic_dashboard.csv"
    sql_file = tmp_path / "create_economic_view.sql"

    pd.DataFrame({
        "country_code": ["CHE"],
        "country": ["Switzerland"],
        "indicator_code": ["NY.GDP.MKTP.CD"],
        "indicator_name": ["GDP"],
        "year": [2020],
        "value": [752000000000]
    }).to_csv(input_file, index=False)

    sql_file.write_text(
        "CREATE OR REPLACE VIEW vw_economic_indicators AS SELECT 1;"
    )

    monkeypatch.setattr(load, "CSV_PATH", input_file)
    monkeypatch.setattr(load, "DASHBOARD_CSV_PATH", output_file)
    monkeypatch.setattr(load, "VIEW_SQL_PATH", sql_file)

    # Mock database engine and its connections
    mock_engine = MagicMock()
    mock_connection = MagicMock()

    mock_engine.begin.return_value.__enter__.return_value = mock_connection
    mock_engine.connect.return_value.__enter__.return_value = mock_connection

    mock_result = MagicMock()
    mock_result.scalar.return_value = 1

    mock_connection.execute.return_value = mock_result

    monkeypatch.setattr(
        load,
        "get_engine",
        lambda: mock_engine
    )

    # Mock pandas database operations
    monkeypatch.setattr(
        pd.DataFrame,
        "to_sql",
        lambda *args, **kwargs: None
    )

    dashboard_data = pd.DataFrame({
        "country_code": ["CHE"],
        "country": ["Switzerland"],
        "year": [2020],
        "gdp": [752000000000]
    })

    monkeypatch.setattr(
        pd,
        "read_sql_query",
        lambda *args, **kwargs: dashboard_data
    )

    # Execute loading process
    load.load_data()

    # Verify expected operations
    assert mock_engine.begin.called
    assert mock_engine.connect.called

    mock_connection.exec_driver_sql.assert_called_once()

    # Verify Tableau CSV was exported
    assert output_file.exists()

    exported_data = pd.read_csv(output_file)

    assert len(exported_data) == 1
    assert exported_data.iloc[0]["country_code"] == "CHE"
