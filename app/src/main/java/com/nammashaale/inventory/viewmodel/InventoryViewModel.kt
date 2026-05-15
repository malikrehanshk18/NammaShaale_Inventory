package com.nammashaale.inventory.viewmodel

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.nammashaale.inventory.data.model.InventoryItem
import com.nammashaale.inventory.data.model.StockTransaction
import com.nammashaale.inventory.repository.InventoryRepository
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.combine
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.launch
import javax.inject.Inject

@HiltViewModel
class InventoryViewModel @Inject constructor(
    private val repository: InventoryRepository
) : ViewModel() {

    private val _searchQuery = MutableStateFlow("")
    val searchQuery = _searchQuery.asStateFlow()

    val inventoryItems: StateFlow<List<InventoryItem>> = _searchQuery
        .combine(repository.getAllItems()) { query, items ->
            if (query.isBlank()) {
                items
            } else {
                items.filter { it.name.contains(query, ignoreCase = true) || it.category.contains(query, ignoreCase = true) }
            }
        }
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5000), emptyList())

    val totalItems = repository.getTotalItemsCount().stateIn(viewModelScope, SharingStarted.WhileSubscribed(5000), 0)
    val totalStock = repository.getTotalStockCount().stateIn(viewModelScope, SharingStarted.WhileSubscribed(5000), 0)
    val lowStockItems = repository.getLowStockItemsCount().stateIn(viewModelScope, SharingStarted.WhileSubscribed(5000), 0)

    val transactions = repository.getAllTransactions().stateIn(viewModelScope, SharingStarted.WhileSubscribed(5000), emptyList())

    fun updateSearchQuery(query: String) {
        _searchQuery.value = query
    }

    fun addItem(name: String, category: String, quantity: Int, condition: String) {
        viewModelScope.launch {
            val item = InventoryItem(
                name = name,
                category = category,
                quantity = quantity,
                dateAdded = System.currentTimeMillis(),
                condition = condition
            )
            repository.addItem(item)
            
            // Log transaction
            repository.addTransaction(
                StockTransaction(
                    itemId = 0,
                    itemName = name,
                    type = "ADDED",
                    quantity = quantity,
                    date = System.currentTimeMillis(),
                    userOrDepartment = "Admin"
                )
            )
        }
    }

    fun deleteItem(item: InventoryItem) {
        viewModelScope.launch {
            repository.deleteItem(item)
        }
    }

    fun issueItem(item: InventoryItem, issueQuantity: Int, department: String) {
        viewModelScope.launch {
            if (item.quantity >= issueQuantity) {
                val updatedItem = item.copy(quantity = item.quantity - issueQuantity)
                repository.updateItem(updatedItem)
                
                repository.addTransaction(
                    StockTransaction(
                        itemId = item.id,
                        itemName = item.name,
                        type = "ISSUED",
                        quantity = issueQuantity,
                        date = System.currentTimeMillis(),
                        userOrDepartment = department
                    )
                )
            }
        }
    }
}
