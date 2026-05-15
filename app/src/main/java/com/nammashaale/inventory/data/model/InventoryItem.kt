package com.nammashaale.inventory.data.model

import androidx.room.Entity
import androidx.room.PrimaryKey

@Entity(tableName = "inventory_items")
data class InventoryItem(
    @PrimaryKey(autoGenerate = true) val id: Int = 0,
    val name: String,
    val category: String,
    val quantity: Int,
    val dateAdded: Long,
    val condition: String = "Good" // Possible values: Good, Fair, Needs Repair
)
