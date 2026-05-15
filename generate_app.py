import os

def create_file(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

base_dir = "d:/nammashaaleinventory"

files = {
    "build.gradle.kts": """// Top-level build file where you can add configuration options common to all sub-projects/modules.
plugins {
    id("com.android.application") version "8.2.0" apply false
    id("org.jetbrains.kotlin.android") version "1.9.22" apply false
    id("com.google.dagger.hilt.android") version "2.50" apply false
}
""",

    "settings.gradle.kts": """pluginManagement {
    repositories {
        google()
        mavenCentral()
        gradlePluginPortal()
    }
}
dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories {
        google()
        mavenCentral()
    }
}

rootProject.name = "Namma Shaale Inventory"
include(":app")
""",

    "gradle.properties": """org.gradle.jvmargs=-Xmx2048m -Dfile.encoding=UTF-8
android.useAndroidX=true
android.nonTransitiveRClass=true
kotlin.code.style=official
""",

    "app/build.gradle.kts": """plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
    id("com.google.dagger.hilt.android")
    id("kotlin-kapt")
}

android {
    namespace = "com.nammashaale.inventory"
    compileSdk = 34

    defaultConfig {
        applicationId = "com.nammashaale.inventory"
        minSdk = 26
        targetSdk = 34
        versionCode = 1
        versionName = "1.0"

        testInstrumentationRunner = "androidx.test.runner.AndroidJUnitRunner"
        vectorDrawables {
            useSupportLibrary = true
        }
    }

    buildTypes {
        release {
            isMinifyEnabled = false
            proguardFiles(getDefaultProguardFile("proguard-android-optimize.txt"), "proguard-rules.pro")
        }
    }
    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    kotlinOptions {
        jvmTarget = "17"
    }
    buildFeatures {
        compose = true
    }
    composeOptions {
        kotlinCompilerExtensionVersion = "1.5.8"
    }
    packaging {
        resources {
            excludes += "/META-INF/{AL2.0,LGPL2.1}"
        }
    }
}

dependencies {
    implementation("androidx.core:core-ktx:1.12.0")
    implementation("androidx.lifecycle:lifecycle-runtime-ktx:2.7.0")
    implementation("androidx.activity:activity-compose:1.8.2")
    implementation(platform("androidx.compose:compose-bom:2024.01.00"))
    implementation("androidx.compose.ui:ui")
    implementation("androidx.compose.ui:ui-graphics")
    implementation("androidx.compose.ui:ui-tooling-preview")
    implementation("androidx.compose.material3:material3")
    
    // Navigation
    implementation("androidx.navigation:navigation-compose:2.7.7")
    
    // Room
    val room_version = "2.6.1"
    implementation("androidx.room:room-runtime:$room_version")
    implementation("androidx.room:room-ktx:$room_version")
    kapt("androidx.room:room-compiler:$room_version")
    
    // Hilt
    implementation("com.google.dagger:hilt-android:2.50")
    kapt("com.google.dagger:hilt-compiler:2.50")
    implementation("androidx.hilt:hilt-navigation-compose:1.1.0")

    // Datastore for simple preferences/login state
    implementation("androidx.datastore:datastore-preferences:1.0.0")
    
    testImplementation("junit:junit:4.13.2")
    androidTestImplementation("androidx.test.ext:junit:1.1.5")
    androidTestImplementation("androidx.test.espresso:espresso-core:3.5.1")
    androidTestImplementation(platform("androidx.compose:compose-bom:2024.01.00"))
    androidTestImplementation("androidx.compose.ui:ui-test-junit4")
    debugImplementation("androidx.compose.ui:ui-tooling")
    debugImplementation("androidx.compose.ui:ui-test-manifest")
}
""",

    "app/src/main/AndroidManifest.xml": """<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:tools="http://schemas.android.com/tools">

    <application
        android:name=".InventoryApp"
        android:allowBackup="true"
        android:dataExtractionRules="@xml/data_extraction_rules"
        android:fullBackupContent="@xml/backup_rules"
        android:icon="@mipmap/ic_launcher"
        android:label="@string/app_name"
        android:roundIcon="@mipmap/ic_launcher_round"
        android:supportsRtl="true"
        android:theme="@style/Theme.NammaShaaleInventory"
        tools:targetApi="31">
        <activity
            android:name=".MainActivity"
            android:exported="true"
            android:theme="@style/Theme.NammaShaaleInventory">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
    </application>

</manifest>
""",

    "app/src/main/res/values/strings.xml": """<resources>
    <string name="app_name">Namma Shaale Inventory</string>
</resources>
""",

    "app/src/main/res/values/themes.xml": """<?xml version="1.0" encoding="utf-8"?>
<resources>
    <style name="Theme.NammaShaaleInventory" parent="android:Theme.Material.Light.NoActionBar" />
</resources>
""",

    "app/src/main/res/xml/backup_rules.xml": """<?xml version="1.0" encoding="utf-8"?>
<full-backup-content xmlns:android="http://schemas.android.com/apk/res/android">
    <include domain="sharedpref" path="."/>
    <include domain="database" path="."/>
    <include domain="file" path="."/>
</full-backup-content>
""",

    "app/src/main/res/xml/data_extraction_rules.xml": """<?xml version="1.0" encoding="utf-8"?>
<data-extraction-rules>
    <cloud-backup>
        <include domain="sharedpref" path="."/>
        <include domain="database" path="."/>
        <include domain="file" path="."/>
    </cloud-backup>
    <device-transfer>
        <include domain="sharedpref" path="."/>
        <include domain="database" path="."/>
        <include domain="file" path="."/>
    </device-transfer>
</data-extraction-rules>
""",

    "app/src/main/java/com/nammashaale/inventory/InventoryApp.kt": """package com.nammashaale.inventory

import android.app.Application
import dagger.hilt.android.HiltAndroidApp

@HiltAndroidApp
class InventoryApp : Application()
""",

    "app/src/main/java/com/nammashaale/inventory/MainActivity.kt": """package com.nammashaale.inventory

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.ui.Modifier
import com.nammashaale.inventory.ui.navigation.InventoryNavGraph
import com.nammashaale.inventory.ui.theme.InventoryTheme
import dagger.hilt.android.AndroidEntryPoint

@AndroidEntryPoint
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContent {
            InventoryTheme {
                Surface(
                    modifier = Modifier.fillMaxSize(),
                    color = MaterialTheme.colorScheme.background
                ) {
                    InventoryNavGraph()
                }
            }
        }
    }
}
""",

    "app/src/main/java/com/nammashaale/inventory/ui/theme/Theme.kt": """package com.nammashaale.inventory.ui.theme

import android.app.Activity
import android.os.Build
import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.darkColorScheme
import androidx.compose.material3.dynamicDarkColorScheme
import androidx.compose.material3.dynamicLightColorScheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.runtime.SideEffect
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.toArgb
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalView
import androidx.core.view.WindowCompat

private val DarkColorScheme = darkColorScheme(
    primary = Color(0xFF90CAF9),
    secondary = Color(0xFFCE93D8),
    tertiary = Color(0xFF80CBC4),
    background = Color(0xFF121212),
    surface = Color(0xFF1E1E1E),
)

private val LightColorScheme = lightColorScheme(
    primary = Color(0xFF1976D2),
    secondary = Color(0xFF9C27B0),
    tertiary = Color(0xFF00897B),
    background = Color(0xFFF5F5F6),
    surface = Color(0xFFFFFFFF),
)

@Composable
fun InventoryTheme(
    darkTheme: Boolean = isSystemInDarkTheme(),
    dynamicColor: Boolean = true,
    content: @Composable () -> Unit
) {
    val colorScheme = when {
        dynamicColor && Build.VERSION.SDK_INT >= Build.VERSION_CODES.S -> {
            val context = LocalContext.current
            if (darkTheme) dynamicDarkColorScheme(context) else dynamicLightColorScheme(context)
        }
        darkTheme -> DarkColorScheme
        else -> LightColorScheme
    }
    val view = LocalView.current
    if (!view.isInEditMode) {
        SideEffect {
            val window = (view.context as Activity).window
            window.statusBarColor = colorScheme.primary.toArgb()
            WindowCompat.getInsetsController(window, view).isAppearanceLightStatusBars = !darkTheme
        }
    }

    MaterialTheme(
        colorScheme = colorScheme,
        content = content
    )
}
""",

    "app/src/main/java/com/nammashaale/inventory/database/AppDatabase.kt": """package com.nammashaale.inventory.database

import androidx.room.Database
import androidx.room.RoomDatabase
import com.nammashaale.inventory.data.model.InventoryItem
import com.nammashaale.inventory.data.model.StockTransaction
import com.nammashaale.inventory.data.model.User

@Database(entities = [User::class, InventoryItem::class, StockTransaction::class], version = 1, exportSchema = false)
abstract class AppDatabase : RoomDatabase() {
    abstract fun userDao(): UserDao
    abstract fun inventoryDao(): InventoryDao
    abstract fun transactionDao(): TransactionDao
}
""",

    "app/src/main/java/com/nammashaale/inventory/database/UserDao.kt": """package com.nammashaale.inventory.database

import androidx.room.Dao
import androidx.room.Insert
import androidx.room.OnConflictStrategy
import androidx.room.Query
import com.nammashaale.inventory.data.model.User

@Dao
interface UserDao {
    @Query("SELECT * FROM users WHERE username = :username LIMIT 1")
    suspend fun getUserByUsername(username: String): User?

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun insertUser(user: User): Long
}
""",

    "app/src/main/java/com/nammashaale/inventory/database/InventoryDao.kt": """package com.nammashaale.inventory.database

import androidx.room.Dao
import androidx.room.Delete
import androidx.room.Insert
import androidx.room.OnConflictStrategy
import androidx.room.Query
import androidx.room.Update
import com.nammashaale.inventory.data.model.InventoryItem
import kotlinx.coroutines.flow.Flow

@Dao
interface InventoryDao {
    @Query("SELECT * FROM inventory_items ORDER BY name ASC")
    fun getAllItems(): Flow<List<InventoryItem>>

    @Query("SELECT * FROM inventory_items WHERE name LIKE '%' || :query || '%'")
    fun searchItems(query: String): Flow<List<InventoryItem>>

    @Query("SELECT * FROM inventory_items WHERE id = :id")
    suspend fun getItemById(id: Int): InventoryItem?

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun insertItem(item: InventoryItem)

    @Update
    suspend fun updateItem(item: InventoryItem)

    @Delete
    suspend fun deleteItem(item: InventoryItem)
    
    @Query("SELECT COUNT(*) FROM inventory_items")
    fun getTotalItemsCount(): Flow<Int>
    
    @Query("SELECT SUM(quantity) FROM inventory_items")
    fun getTotalStockCount(): Flow<Int?>
    
    @Query("SELECT COUNT(*) FROM inventory_items WHERE quantity <= 5")
    fun getLowStockItemsCount(): Flow<Int>
}
""",

    "app/src/main/java/com/nammashaale/inventory/database/TransactionDao.kt": """package com.nammashaale.inventory.database

import androidx.room.Dao
import androidx.room.Insert
import androidx.room.Query
import com.nammashaale.inventory.data.model.StockTransaction
import kotlinx.coroutines.flow.Flow

@Dao
interface TransactionDao {
    @Query("SELECT * FROM transactions ORDER BY date DESC")
    fun getAllTransactions(): Flow<List<StockTransaction>>

    @Insert
    suspend fun insertTransaction(transaction: StockTransaction)
}
""",

    "app/src/main/java/com/nammashaale/inventory/di/AppModule.kt": """package com.nammashaale.inventory.di

import android.content.Context
import androidx.room.Room
import com.nammashaale.inventory.database.AppDatabase
import dagger.Module
import dagger.Provides
import dagger.hilt.InstallIn
import dagger.hilt.android.qualifiers.ApplicationContext
import dagger.hilt.components.SingletonComponent
import javax.inject.Singleton

@Module
@InstallIn(SingletonComponent::class)
object AppModule {

    @Provides
    @Singleton
    fun provideDatabase(@ApplicationContext context: Context): AppDatabase {
        return Room.databaseBuilder(
            context,
            AppDatabase::class.java,
            "namma_shaale_db"
        ).build()
    }

    @Provides
    fun provideUserDao(db: AppDatabase) = db.userDao()

    @Provides
    fun provideInventoryDao(db: AppDatabase) = db.inventoryDao()

    @Provides
    fun provideTransactionDao(db: AppDatabase) = db.transactionDao()
}
""",

    "app/src/main/java/com/nammashaale/inventory/data/model/InventoryItem.kt": """package com.nammashaale.inventory.data.model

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
""",

    "app/src/main/java/com/nammashaale/inventory/data/model/StockTransaction.kt": """package com.nammashaale.inventory.data.model

import androidx.room.Entity
import androidx.room.PrimaryKey

@Entity(tableName = "transactions")
data class StockTransaction(
    @PrimaryKey(autoGenerate = true) val id: Int = 0,
    val itemId: Int,
    val itemName: String,
    val type: String, // "ISSUED" or "RETURNED" or "ADDED"
    val quantity: Int,
    val date: Long,
    val userOrDepartment: String
)
""",

    "app/src/main/java/com/nammashaale/inventory/data/model/User.kt": """package com.nammashaale.inventory.data.model

import androidx.room.Entity
import androidx.room.PrimaryKey

@Entity(tableName = "users")
data class User(
    @PrimaryKey(autoGenerate = true) val id: Int = 0,
    val username: String,
    val passwordHash: String, // Storing hash ideally, but simple string for demo
    val role: String = "Admin"
)
""",

    "app/src/main/java/com/nammashaale/inventory/repository/InventoryRepository.kt": """package com.nammashaale.inventory.repository

import com.nammashaale.inventory.data.model.InventoryItem
import com.nammashaale.inventory.data.model.StockTransaction
import com.nammashaale.inventory.database.InventoryDao
import com.nammashaale.inventory.database.TransactionDao
import kotlinx.coroutines.flow.Flow
import javax.inject.Inject

class InventoryRepository @Inject constructor(
    private val inventoryDao: InventoryDao,
    private val transactionDao: TransactionDao
) {
    fun getAllItems(): Flow<List<InventoryItem>> = inventoryDao.getAllItems()
    
    fun searchItems(query: String): Flow<List<InventoryItem>> = inventoryDao.searchItems(query)
    
    suspend fun getItemById(id: Int): InventoryItem? = inventoryDao.getItemById(id)
    
    suspend fun addItem(item: InventoryItem) {
        inventoryDao.insertItem(item)
    }
    
    suspend fun updateItem(item: InventoryItem) {
        inventoryDao.updateItem(item)
    }
    
    suspend fun deleteItem(item: InventoryItem) {
        inventoryDao.deleteItem(item)
    }
    
    fun getTotalItemsCount() = inventoryDao.getTotalItemsCount()
    fun getTotalStockCount() = inventoryDao.getTotalStockCount()
    fun getLowStockItemsCount() = inventoryDao.getLowStockItemsCount()
    
    // Transactions
    fun getAllTransactions(): Flow<List<StockTransaction>> = transactionDao.getAllTransactions()
    
    suspend fun addTransaction(transaction: StockTransaction) {
        transactionDao.insertTransaction(transaction)
    }
}
""",

    "app/src/main/java/com/nammashaale/inventory/viewmodel/InventoryViewModel.kt": """package com.nammashaale.inventory.viewmodel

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
""",

    "app/src/main/java/com/nammashaale/inventory/ui/navigation/NavGraph.kt": """package com.nammashaale.inventory.ui.navigation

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
""",

    "app/src/main/java/com/nammashaale/inventory/ui/screens/LoginScreen.kt": """package com.nammashaale.inventory.ui.screens

import androidx.compose.foundation.layout.*
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.text.input.PasswordVisualTransformation
import androidx.compose.ui.unit.dp
import com.nammashaale.inventory.viewmodel.AuthViewModel

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun LoginScreen(
    viewModel: AuthViewModel,
    onLoginSuccess: () -> Unit,
    onNavigateToRegister: () -> Unit
) {
    var username by remember { mutableStateOf("") }
    var password by remember { mutableStateOf("") }
    val authState by viewModel.authState.collectAsState()

    LaunchedEffect(authState) {
        if (authState is AuthViewModel.AuthState.Authenticated) {
            onLoginSuccess()
        }
    }

    Scaffold(
        topBar = { TopAppBar(title = { Text("Namma Shaale Login") }) }
    ) { padding ->
        Column(
            modifier = Modifier
                .fillMaxSize()
                .padding(padding)
                .padding(16.dp),
            verticalArrangement = Arrangement.Center,
            horizontalAlignment = Alignment.CenterHorizontally
        ) {
            Text("Welcome to Namma Shaale Inventory", style = MaterialTheme.typography.titleLarge)
            Spacer(modifier = Modifier.height(32.dp))
            
            OutlinedTextField(
                value = username,
                onValueChange = { username = it },
                label = { Text("Username") },
                modifier = Modifier.fillMaxWidth()
            )
            Spacer(modifier = Modifier.height(16.dp))
            
            OutlinedTextField(
                value = password,
                onValueChange = { password = it },
                label = { Text("Password") },
                visualTransformation = PasswordVisualTransformation(),
                modifier = Modifier.fillMaxWidth()
            )
            Spacer(modifier = Modifier.height(24.dp))
            
            if (authState is AuthViewModel.AuthState.Error) {
                Text((authState as AuthViewModel.AuthState.Error).message, color = MaterialTheme.colorScheme.error)
                Spacer(modifier = Modifier.height(8.dp))
            }
            
            Button(
                onClick = { viewModel.login(username, password) },
                modifier = Modifier.fillMaxWidth()
            ) {
                Text("Login")
            }
            Spacer(modifier = Modifier.height(16.dp))
            TextButton(onClick = onNavigateToRegister) {
                Text("Don't have an account? Register")
            }
        }
    }
}
""",

    "app/src/main/java/com/nammashaale/inventory/ui/screens/RegisterScreen.kt": """package com.nammashaale.inventory.ui.screens

import androidx.compose.foundation.layout.*
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.text.input.PasswordVisualTransformation
import androidx.compose.ui.unit.dp
import com.nammashaale.inventory.viewmodel.AuthViewModel

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun RegisterScreen(
    viewModel: AuthViewModel,
    onRegisterSuccess: () -> Unit,
    onNavigateToLogin: () -> Unit
) {
    var username by remember { mutableStateOf("") }
    var password by remember { mutableStateOf("") }
    val authState by viewModel.authState.collectAsState()

    LaunchedEffect(authState) {
        if (authState is AuthViewModel.AuthState.Authenticated) {
            onRegisterSuccess()
        }
    }

    Scaffold(
        topBar = { TopAppBar(title = { Text("Register") }) }
    ) { padding ->
        Column(
            modifier = Modifier
                .fillMaxSize()
                .padding(padding)
                .padding(16.dp),
            verticalArrangement = Arrangement.Center,
            horizontalAlignment = Alignment.CenterHorizontally
        ) {
            Text("Create an Account", style = MaterialTheme.typography.titleLarge)
            Spacer(modifier = Modifier.height(32.dp))
            
            OutlinedTextField(
                value = username,
                onValueChange = { username = it },
                label = { Text("Username") },
                modifier = Modifier.fillMaxWidth()
            )
            Spacer(modifier = Modifier.height(16.dp))
            
            OutlinedTextField(
                value = password,
                onValueChange = { password = it },
                label = { Text("Password") },
                visualTransformation = PasswordVisualTransformation(),
                modifier = Modifier.fillMaxWidth()
            )
            Spacer(modifier = Modifier.height(24.dp))
            
            Button(
                onClick = { viewModel.register(username, password) },
                modifier = Modifier.fillMaxWidth()
            ) {
                Text("Register")
            }
            Spacer(modifier = Modifier.height(16.dp))
            TextButton(onClick = onNavigateToLogin) {
                Text("Already have an account? Login")
            }
        }
    }
}
""",

    "app/src/main/java/com/nammashaale/inventory/ui/screens/DashboardScreen.kt": """package com.nammashaale.inventory.ui.screens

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
""",

    "app/src/main/java/com/nammashaale/inventory/ui/screens/InventoryScreen.kt": """package com.nammashaale.inventory.ui.screens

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
""",

    "app/src/main/java/com/nammashaale/inventory/ui/screens/AddItemScreen.kt": """package com.nammashaale.inventory.ui.screens

import androidx.compose.foundation.layout.*
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.ArrowBack
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.hilt.navigation.compose.hiltViewModel
import com.nammashaale.inventory.viewmodel.InventoryViewModel

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun AddItemScreen(
    onNavigateBack: () -> Unit,
    viewModel: InventoryViewModel = hiltViewModel()
) {
    var name by remember { mutableStateOf("") }
    var category by remember { mutableStateOf("") }
    var quantity by remember { mutableStateOf("") }
    var condition by remember { mutableStateOf("Good") }

    Scaffold(
        topBar = { 
            TopAppBar(
                title = { Text("Add New Item") },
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
                value = name,
                onValueChange = { name = it },
                label = { Text("Item Name") },
                modifier = Modifier.fillMaxWidth()
            )
            Spacer(modifier = Modifier.height(8.dp))
            OutlinedTextField(
                value = category,
                onValueChange = { category = it },
                label = { Text("Category") },
                modifier = Modifier.fillMaxWidth()
            )
            Spacer(modifier = Modifier.height(8.dp))
            OutlinedTextField(
                value = quantity,
                onValueChange = { quantity = it },
                label = { Text("Quantity") },
                modifier = Modifier.fillMaxWidth()
            )
            Spacer(modifier = Modifier.height(8.dp))
            OutlinedTextField(
                value = condition,
                onValueChange = { condition = it },
                label = { Text("Condition (Good/Fair/Needs Repair)") },
                modifier = Modifier.fillMaxWidth()
            )
            Spacer(modifier = Modifier.height(24.dp))
            Button(
                onClick = {
                    val q = quantity.toIntOrNull() ?: 0
                    if (name.isNotBlank() && category.isNotBlank() && q > 0) {
                        viewModel.addItem(name, category, q, condition)
                        onNavigateBack()
                    }
                },
                modifier = Modifier.fillMaxWidth()
            ) {
                Text("Save Item")
            }
        }
    }
}
""",

    "app/src/main/java/com/nammashaale/inventory/ui/screens/TrackStockScreen.kt": """package com.nammashaale.inventory.ui.screens

import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.ArrowBack
import androidx.compose.material3.*
import androidx.compose.runtime.Composable
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.getValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.unit.dp
import androidx.hilt.navigation.compose.hiltViewModel
import com.nammashaale.inventory.data.model.StockTransaction
import com.nammashaale.inventory.viewmodel.InventoryViewModel
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun TrackStockScreen(
    onNavigateBack: () -> Unit,
    viewModel: InventoryViewModel = hiltViewModel()
) {
    val transactions by viewModel.transactions.collectAsState()

    Scaffold(
        topBar = { 
            TopAppBar(
                title = { Text("Stock History") },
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
            LazyColumn {
                items(transactions) { tx ->
                    TransactionCard(tx)
                    Spacer(modifier = Modifier.height(8.dp))
                }
            }
        }
    }
}

@Composable
fun TransactionCard(tx: StockTransaction) {
    val dateFormat = SimpleDateFormat("dd MMM yyyy, HH:mm", Locale.getDefault())
    val dateStr = dateFormat.format(Date(tx.date))
    val isAdded = tx.type == "ADDED"

    Card(modifier = Modifier.fillMaxWidth()) {
        Row(modifier = Modifier.padding(16.dp).fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
            Column {
                Text(tx.itemName, style = MaterialTheme.typography.titleMedium)
                Text("${tx.type} to: ${tx.userOrDepartment}", style = MaterialTheme.typography.bodyMedium)
                Text(dateStr, style = MaterialTheme.typography.bodySmall, color = Color.Gray)
            }
            Text(
                text = if (isAdded) "+${tx.quantity}" else "-${tx.quantity}",
                style = MaterialTheme.typography.titleLarge,
                color = if (isAdded) Color(0xFF388E3C) else Color(0xFFD32F2F)
            )
        }
    }
}
"""
}

for path, content in files.items():
    create_file(os.path.join(base_dir, path), content)

print("Files created successfully.")
