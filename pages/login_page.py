class LoginPage:
    def __init__(self, page):
        self.page = page
        self.open_button = page.locator("a.login-link")
        self.username = page.locator("#username")
        self.password = page.locator("#password")
        self.submit_button = page.locator("button.login-submit-button")
        self.loader = page.locator("button.login-submit-button.is-loading")
        self.error = page.locator("div.login-error-inline")

    def open(self,url):
        self.page.goto(url)
        self.open_button.click()
    def login(self, username, password):
        self.username.fill(username)
        self.password.fill(password)
        self.submit_button.click()



