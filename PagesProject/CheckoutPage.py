from playwright.sync_api import expect

from PagesProject.BasePage import BasePage

class CheckoutPage(BasePage):
    def __init__(self, page):
        super().__init__(page)

    #locators
        self.nom_produit = self.page.locator('.product-title')
        self.champ_quantite_produit = self.page.locator('input[data-test="product-quantity"]')

    #methodes

    def verifier_que_les_produits_sont_dans_le_panier(self, nom_produit):
        article = expect(self.page.locator(".product-title")).to_have_text(nom_produit)

    def modifier_quantite_panier(self, quantite):
        self.saisir_du_text_dans_le_champ(self.champ_quantite_produit, quantite)

    def verifier_la_quantite_panier(self, quantite):
        expect(self.champ_quantite_produit).to_have_value(quantite)