package com.nammashaale.inventory.ui.screens

import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.*
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Add
import androidx.compose.material.icons.filled.List
import androidx.compose.material.icons.filled.Timeline
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.unit.dp
import androidx.hilt.navigation.compose.hiltViewModel
import com.nammashaale.inventory.viewmodel.InventoryViewModel

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun DashboardScreen(
    onNavigateToInventory: () -> Unit,
    onNavigateToAddItem: () -> Unit,
    onNavigateToTrackStock: () -> Unit,
    onLogout: () -> Unit,
    viewModel: InventoryViewModel = hiltViewModel()
) {
    val totalItems by viewModel.totalItems.collectAsState()
    val totalStock by viewModel.totalStock.collectAsState()
    val lowStockItems by viewModel.lowStockItems.collectAsState()

    Scaffold(
        topBar = { 
            TopAppBar(
                title = { Text("Dashboard") },
                actions = {
                    TextButton(onClick = onLogout) {
                        Text("Logout", color = MaterialTheme.colorScheme.error)
                    }
                }
            ) 
        }
    ) { padding ->
        Column(
            modifier = Modifier
                .fillMaxSize()
                .padding(padding)
                .padding(16.dp)
        ) {
            Text("Overview", style = MaterialTheme.typography.titleLarge)
            Spacer(modifier = Modifier.height(16.dp))
            
            Row(modifier = Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                StatCard(modifier = Modifier.weight(1f), title = "Total Items", value = totalItems.toString())
                StatCard(modifier = Modifier.weight(1f), title = "Total Stock", value = (totalStock ?: 0).toString())
                StatCard(modifier = Modifier.weight(1f), title = "Low Stock", value = lowStockItems.toString(), color = MaterialTheme.colorScheme.errorContainer)
            }
            
            Spacer(modifier = Modifier.height(32.dp))
            Text("Quick Actions", style = MaterialTheme.typography.titleLarge)
            Spacer(modifier = Modifier.height(16.dp))
            
            ActionCard(icon = Icons.Default.List, title = "View Inventory", onClick = onNavigateToInventory)
            Spacer(modifier = Modifier.height(8.dp))
            ActionCard(icon = Icons.Default.Add, title = "Add New Item", onClick = onNavigateToAddItem)
            Spacer(modifier = Modifier.height(8.dp))
            ActionCard(icon = Icons.Default.Timeline, title = "Track Orders/Usage", onClick = onNavigateToTrackStock)
        }
    }
}

@Composable
fun StatCard(modifier: Modifier = Modifier, title: String, value: String, color: androidx.compose.ui.graphics.Color = MaterialTheme.colorScheme.surfaceVariant) {
    Card(modifier = modifier.height(100.dp), colors = CardDefaults.cardColors(containerColor = color)) {
        Column(modifier = Modifier.padding(16.dp).fillMaxSize(), verticalArrangement = Arrangement.Center) {
            Text(title, style = MaterialTheme.typography.bodyMedium)
            Text(value, style = MaterialTheme.typography.headlineMedium)
        }
    }
}

@Composable
fun ActionCard(icon: ImageVector, title: String, onClick: () -> Unit) {
    Card(
        modifier = Modifier.fillMaxWidth().clickable(onClick = onClick),
        colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.secondaryContainer)
    ) {
        Row(modifier = Modifier.padding(16.dp)) {
            Icon(imageVector = icon, contentDescription = title)
            Spacer(modifier = Modifier.width(16.dp))
            Text(title, style = MaterialTheme.typography.titleMedium)
        }
    }
}
