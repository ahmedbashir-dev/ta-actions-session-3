from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class UserFeedPage(BasePage):
    LOGGED_IN_ACTIONS = (
        By.XPATH,
        "//span[contains(@class,'text-lg mx-2 cursor-pointer')]",
    )
    MODAL = (By.CSS_SELECTOR, "div[role='dialog'][aria-label='New Post']")
    CAPTION = (By.XPATH, "//input[@type='text' and @placeholder='Your Thoughts...']")
    FILE_INPUT = (By.ID, "image")
    SUBMIT = (By.XPATH, "//input[@type='submit']")
    POST_TEXT_INPUT = (
        By.XPATH,
        "//input[@placeholder = 'Tell your friends about your thoughts...']",
    )
    FIRST_POST_TEXT = (
        By.XPATH,
        "(//span[@class='text-white text-sm lg:text-base w-full px-5 my-2 font-light tracking-wider'])[1]",
    )

    def is_logged_in(self):
        actions = self.find_all(self.LOGGED_IN_ACTIONS)
        return len(actions) == 2

    def open_post_modal(self):
        self.click(self.POST_TEXT_INPUT)

    def wait_until_closed(self):
        self.wait.until(EC.invisibility_of_element_located(self.MODAL))

    def is_post_modal_open(self):
        return self.is_visible(self.MODAL)

    def enter_caption(self, text):
        self.type(self.CAPTION, text)
        return self

    def submit(self):
        self.click(self.SUBMIT)

    def create_post(self, caption):
        self.enter_caption(caption)
        self.submit()

    def get_latest_added_post_text(self, text_to_match):
        return self.wait.until(
            EC.text_to_be_present_in_element(self.FIRST_POST_TEXT, text_to_match)
        )
