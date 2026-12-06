import time

import allure
from PagesProject.HomePage import HomePage
from PagesProject.LoginPage import LoginPage
from PagesProject.FicheProduitPage import FicheProduitPage
from PagesProject.FavorisPage import FavorisPage


@allure.feature('Favorites')
@allure.story('US-FAVORITES')
@allure.description('Ajout d’un produit aux favoris')
def test_Ajout_d_un_produit_aux_favoris(setup, credentials_user):
    '''Ajout d’un produit aux favoris'''
    home_page = HomePage(setup)
    login_page = LoginPage(setup)
    fiche_produit_panier = FicheProduitPage(setup)
    favoris_page = FavorisPage(setup)

    with  allure.step('connexion'):
        home_page.cliquer_sur_se_connecter()
        login_page.remplir_les_credentials(credentials_user["email"],credentials_user["password"])
        login_page.cliquer_sur_bouton_connexion()
        home_page.verifier_redirection_vers_page_mon_compte()
        home_page.cliquer_sur_le_bouton_accueil()

    with allure.step('ajout article au panier'):
        home_page.ouvrir_fiche_produit("Thor Hammer")
        fiche_produit_panier.cliquer_sur_ajouter_aux_favoris()

    with allure.step('l article est visible dans le panier'):
        home_page.ouvrir_menu_user()
        home_page.ouvrir_page_favoris()
        favoris_page.verifier_la_presence_du_produit("Thor Hammer")





