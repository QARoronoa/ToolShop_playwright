import allure
from PagesProject.HomePage import HomePage
from PagesProject.FicheProduitPage import FicheProduitPage
from PagesProject.CheckoutPage import CheckoutPage

@allure.feature('cart')
@allure.story('US-CART')
@allure.description('Modifier la quantité du produit dans le panier')
def test_modifier_quantite_produit_dans_le_panier(setup):

    home_page = HomePage(setup)
    fiche_produit_panier = FicheProduitPage(setup)
    checkout_page = CheckoutPage(setup)

    with allure.step('ajouter un produit dans le panier'):
        home_page.ouvrir_fiche_produit("Thor Hammer")
        fiche_produit_panier.cliquer_sur_bouton_ajouter_panier()
        fiche_produit_panier.verifier_la_presence_du_toast_ajout_panier_reussi()

    with allure.step("cliquer sur le bouton panier"):
        home_page.cliquer_sur_le_bouton_panier()

    with allure.step('modification de la quantité du produit dans le panier'):
        checkout_page.modifier_quantite_panier("2")

    with allure.step('la quantité est conforme'):
        checkout_page.verifier_la_quantite_panier("2")


