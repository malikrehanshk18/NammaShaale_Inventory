package com.nammashaale.inventory.ui.screens

import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.ArrowBack
import androidx.compose.material.icons.filled.Delete
import androidx.compose.material.icons.filled.Send
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.hilt.navigation.compose.hiltViewModel
import com.nammashaale.inventory.viewmodel.InventoryViewModel
import com.nammashaale.inventory.data.model.InventoryItem

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun InventoryScreen(
    onNavigateBack: () -> Unit,
    viewModel: InventoryViewModel = hiltViewModel()
) {
    val items by viewModel.inventoryItems.collectAsState()
    val searchQuery by viewModel.searchQuery.collectAsState()
    
    var itemToIssue by remember { mutableStateOf<InventoryItem?>(null) }

    Scaffold(
        topBar = { 
            TopAppBar(
                title = { Text("Inventory List") },
                navigationIcon = {
                    IconButton(onClick = onNavigateBack) {
                        Icon(Icons.Default.ArrowBack, contentDescription = "Back")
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
            OutlinedTextField(
                value = searchQuery,
                onValueChange = { viewModel.updateSearchQuery(it) },
                label = { Text("Search by name or category") },
                modifier = Modifier.fillMaxWidth()
            )
            Spacer(modifier = Modifier.height(16.dp))
            
            LazyColumn {
                items(items) { item ->
                    InventoryItemCard(
                        item = item, 
                        onDelete = { viewModel.deleteItem(item) },
                        onIssue = { itemToIssue = item }
                    )
                    Spacer(modifier = Modifier.height(8.dp))
                }
            }
        }
    }
    
    itemToIssue?.let { item ->
        var quantity by remember { mutableStateOf("") }
        var department by remember { mutableStateOf("") }
        
        AlertDialog(
            onDismissRequest = { itemToIssue = null },
            title = { Text("Issue ${item.name}") },
            text = {
                Column {
                    Text("Available: ${item.quantity}")
                    Spacer(modifier = Modifier.height(8.dp))
                    OutlinedTextField(
                        value = quantity,
                        onValueChange = { quantity = it },
                        label = { Text("Quantity to issue") }
                    )
                    Spacer(modifier = Modifier.height(8.dp))
                    OutlinedTextField(
                        value = department,
                        onValueChange = { department = it },
                        label = { Text("Department/User") }
                    )
                }
            },
            confirmButton = {
                Button(onClick = {
                    val q = quantity.toIntOrNull()
                    if (q != null && q > 0 && q <= item.quantity && department.isNotBlank()) {
                        viewModel.issueItem(item, q, department)
                        itemToIssue = null
                    }
                }) {
                    Text("Issue")
                }
            },
            dismissButton = {
                TextButton(onClick = { itemToIssue = null }) {
                    Text("Cancel")
                }
            }
        )
    }
}

@Composable
fun InventoryItemCard(item: InventoryItem, onDelete: () -> Unit, onIssue: () -> Unit) {
    Card(modifier = Modifier.fillMaxWidth(), elevation = CardDefaults.cardElevation(defaultElevation = 2.dp)) {
        Row(modifier = Modifier.padding(16.dp).fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
            Column {
                Text(item.name, style = MaterialTheme.typography.titleMedium)
                Text("Category: ${item.category}", style = MaterialTheme.typography.bodyMedium)
                Text("Quantity: ${item.quantity}", style = MaterialTheme.typography.bodyMedium)
                Text("Condition: ${item.condition}", style = MaterialTheme.typography.bodySmall)
            }
            Column {
                IconButton(onClick = onIssue) { Icon(Icons.Default.Send, contentDescription = "Issue") }
                IconButton(onClick = onDelete) { Icon(Icons.Default.Delete, contentDescription = "Delete") }
            }
        }
    }
}
