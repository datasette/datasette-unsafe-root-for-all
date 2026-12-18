from datasette.app import Datasette
import pytest


@pytest.mark.asyncio
async def test_plugin_is_installed():
    datasette = Datasette(memory=True)
    response = await datasette.client.get("/-/plugins.json")
    assert response.status_code == 200
    installed_plugins = {p["name"] for p in response.json()}
    assert "datasette-unsafe-root-for-all" in installed_plugins


@pytest.mark.asyncio
async def test_anonymous_request_is_root():
    datasette = Datasette(memory=True)
    response = await datasette.client.get("/-/actor.json")
    assert response.status_code == 200
    assert response.json()["actor"] == {"id": "root"}
