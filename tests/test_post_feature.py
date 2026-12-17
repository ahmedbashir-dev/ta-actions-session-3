import pytest

from utils.data_loader import load_json

data = load_json("post_captions.json")


@pytest.mark.parametrize("post_caption", data.get("post_captions"))
def test_caption_only_post(login_page, post_caption):
    feed_page = login_page.login("johndoe@example.com", "admin123")
    feed_page.open_post_modal()
    assert feed_page.is_post_modal_open()
    feed_page.create_post(post_caption)
    feed_page.wait_until_closed()
    assert feed_page.get_latest_added_post_text(post_caption)
