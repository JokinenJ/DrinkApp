import pytest


@pytest.fixture
def page(playwright, browser_type_launch_args, tmp_path):
    existing_args = list(browser_type_launch_args.get("args", []))
    launch_args = {
        **browser_type_launch_args,
        "args": [
            *existing_args,
            "--app=http://localhost:8550",
            "--window-size=376,840",
            "--window-position=750,60",
        ],
    }

    context = playwright.chromium.launch_persistent_context(
        user_data_dir=str(tmp_path),
        no_viewport=True,
        **launch_args,
    )
    p = context.pages[0]
    yield p
    context.close()