package com.nammashaale.inventory.ui.navigation

import androidx.compose.runtime.Composable
import androidx.hilt.navigation.compose.hiltViewModel
import androidx.navigation.compose.NavHost
import androidx.navigation.compose.composable
import androidx.navigation.compose.rememberNavController
import com.nammashaale.inventory.ui.screens.DashboardScreen
import com.nammashaale.inventory.ui.screens.LoginScreen
import com.nammashaale.inventory.ui.screens.RegisterScreen
import com.nammashaale.inventory.ui.screens.InventoryScreen
import com.nammashaale.inventory.ui.screens.AddItemScreen
import com.nammashaale.inventory.ui.screens.TrackStockScreen
import com.nammashaale.inventory.viewmodel.AuthViewModel

@Composable
fun InventoryNavGraph() {
    val navController = rememberNavController()

    NavHost(navController = navController, startDestination = "login") {
        composable("login") {
            val authViewModel = hiltViewModel<AuthViewModel>()
            LoginScreen(
                viewModel = authViewModel,
                onLoginSuccess = {
                    navController.navigate("dashboard") {
                        popUpTo("login") { inclusive = true }
                    }
                },
                onNavigateToRegister = {
                    navController.navigate("register")
                }
            )
        }
        
        composable("register") {
            val authViewModel = hiltViewModel<AuthViewModel>()
            RegisterScreen(
                viewModel = authViewModel,
                onRegisterSuccess = {
                    navController.navigate("dashboard") {
                        popUpTo("login") { inclusive = true }
                    }
                },
                onNavigateToLogin = {
                    navController.popBackStack()
                }
            )
        }

        composable("dashboard") {
            DashboardScreen(
                onNavigateToInventory = { navController.navigate("inventory") },
                onNavigateToAddItem = { navController.navigate("add_item") },
                onNavigateToTrackStock = { navController.navigate("track_stock") },
                onLogout = {
                    navController.navigate("login") {
                        popUpTo("dashboard") { inclusive = true }
                    }
                }
            )
        }

        composable("inventory") {
            InventoryScreen(
                onNavigateBack = { navController.popBackStack() }
            )
        }

        composable("add_item") {
            AddItemScreen(
                onNavigateBack = { navController.popBackStack() }
            )
        }

        composable("track_stock") {
            TrackStockScreen(
                onNavigateBack = { navController.popBackStack() }
            )
        }
    }
}
