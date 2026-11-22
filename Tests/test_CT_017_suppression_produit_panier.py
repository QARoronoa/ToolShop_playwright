import time

import allure
from PagesProject.HomePage import HomePage
from PagesProject.FicheProduitPage import FicheProduitPage
from PagesProject.CheckoutPage import CheckoutPage

@allure.feature('cart')
@allure.story('US-CART')
@allure.description('Supprimer produit dans le panier')
def test_supprimer_produit_du_panier(setup):

    home_page = HomePage(setup)
    fiche_produit_panier = FicheProduitPage(setup)
    checkout_page = CheckoutPage(setup)

    with allure.step('ajouter un produit dans le panier'):
        home_page.ouvrir_fiche_produit("Thor Hammer")
        fiche_produit_panier.cliquer_sur_bouton_ajouter_panier()
        fiche_produit_panier.verifier_la_presence_du_toast_ajout_panier_reussi()

    with allure.step("cliquer sur le bouton panier"):
        home_page.cliquer_sur_le_bouton_panier()

    with allure.step("clique bouton suppression article"):
        checkout_page.cliquer_sur_suppression_produit()

    with allure.step("message panier vide est present"):
        checkout_page.verifier_la_presence_du_message_panier_vide()
