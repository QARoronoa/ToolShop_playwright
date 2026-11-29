from playwright.sync_api import expect

from PagesProject.BasePage import BasePage

class CheckoutPage(BasePage):
    def __init__(self, page):
        super().__init__(page)

    #locators
        self.nom_produit = self.page.locator('.product-title')
        self.champ_quantite_produit = self.page.locator('input[data-test="product-quantity"]')
        self.bouton_suppression_produit = self.page.locator(".btn-danger")
        self.message_panier_vide = self.page.locator(".ng-star-inserted p", has_text="Le panier est vide. Rien à afficher.")
        self.prix_panier = self.page.locator("span[data-test='product-price']")

    #methodes

    def verifier_que_les_produits_sont_dans_le_panier(self, nom_produit):
        article = expect(self.page.locator(".product-title")).to_have_text(nom_produit)

    def modifier_quantite_panier(self, quantite):
        self.saisir_du_text_dans_le_champ(self.champ_quantite_produit, quantite)

    def verifier_la_quantite_panier(self, quantite):
        expect(self.champ_quantite_produit).to_have_value(quantite)

    def cliquer_sur_suppression_produit(self):
        self.cliquer_sur_un_element(self.bouton_suppression_produit)

    def verifier_la_presence_du_message_panier_vide(self):
        expect(self.message_panier_vide).to_have_text("Le panier est vide. Rien à afficher.")

    def verifier_prix_article(self,prix_attendu):
        expect(self.prix_panier).to_have_text(prix_attendu)