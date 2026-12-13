import allure
from PagesProject.HomePage import HomePage
from PagesProject.FicheProduitPage import FicheProduitPage
from PagesProject.CheckoutPage import CheckoutPage


@allure.feature('Checkout')
@allure.story('US-CHECKOUT')
@allure.description('Accès au checkout depuis un panier contenant un produit')
def test_acceder_au_checkout_produit_dans_le_panier(setup, credentials_user):
    home_page = HomePage(setup)
    fiche_produit_panier = FicheProduitPage(setup)
    checkout_page = CheckoutPage(setup)

    with allure.step('ajout article au panier'):
        home_page.ouvrir_fiche_produit("Thor Hammer")
        fiche_produit_panier.cliquer_sur_bouton_ajouter_panier()
        home_page.cliquer_sur_le_bouton_panier()

    with allure.step('Le produit est visible dans le panier'):
        checkout_page.verifier_titre_le_titre_de_la_page("Checkout - Practice Software Testing - Toolshop - v5.0")
        checkout_page.verifier_que_les_produits_sont_dans_le_panier("Thor Hammer")