from playwright.sync_api import expect

from PagesProject.BasePage import BasePage

class FavorisPage(BasePage):
    def __init__(self, page):
        super().__init__(page)

        #locators
        self.nom_article = self.page.locator('.card-title')
        self.bouton_delete = self.page.locator('button[data-test="delete"]')

    #methodes
    def verifier_la_presence_du_produit(self, produit):
        expect(self.nom_article).to_have_text(produit)

    def supprimer_produit_favoris(self):
        self.cliquer_sur_un_element(self.bouton_delete)

    def verifier_suppression_produit(self):
        expect(self.nom_article).not_to_be_visible()