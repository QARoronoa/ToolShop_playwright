from playwright.sync_api import expect

from PagesProject.BasePage import BasePage

class FavorisPage(BasePage):
    def __init__(self, page):
        super().__init__(page)

        #locators
        self.nom_article = self.page.locator('.card-title')

    #methodes
    def verifier_la_presence_du_produit(self, produit):
        expect(self.nom_article).to_have_text(produit)