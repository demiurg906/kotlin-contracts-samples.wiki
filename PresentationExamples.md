----------------------------------------------------

**Checked exceptions**

```kotlin
fun throwsFNFE() {
    throw FileNotFoundException()
}

fun runCatching(block: () -> Unit) {
    try {
        block()
    } catch (e: IOException) {
        ...
    }
}

fun foo() {
    throwsFNFE() // WARNING
}
```

----------------------------------------------------

**Suspend in synchronize**

```kotlin
suspend fun sendSomething() {
    ...
}

suspend fun foo(lock: Any) {
    synchronized(lock) {
        doSomething() // WARNING
    }
}
```

----------------------------------------------------

**Safe builders**

```kotlin
class Builder {
    fun setX(value: Int) {...}
    ...
    fun build(): Foo {...}
}

fun build(init: Builder.() -> Unit): Foo {
    val builder = Buider()
    builder.init()
    return builder.build()
}
```

----------------------------------------------------

**Thread contexts**

```kotlin
fun updateDocument(...) {...}

fun invokeLater(block: () -> Unit) {
    runInEDT(block)
}
```

----------------------------------------------------

**Transactions**

```kotlin
fun sendData(data: Data) {
    val transaction = Transaction()
    transaction.start()
    transaction.setData(data)
    transaction.commit()
}
```

----------------------------------------------------

**Exceptions example**

```kotlin
fun throwsIOException() {
    contract {
        requires(Catch<IOException>())
    }
    throw FileNotFoundException()
}

fun runCatching(block: () -> Unit) {
    contract {
        block provides Catch<IOException>()
    }
    try {
        block()
    } catch (e: IOException) {
        ...
    }
}

fun test() {
    ...
    runCatching {
        ...
        throwsIOException()
        ...
    }
    ...
    throwsIOException()
    ...
}
```

----------------------------------------------------

**Safe builders example**

```kotlin
data class Foo(val x: Int)

class FooBuilder {
    private var x: Int? = null
    fun setX(value: Int) {
        // provides Call(setX)
        x = value
    }
    fun build() = Foo(x!!)
}

fun buildFoo(init: FooBuilder.() -> Unit) {
    // init requires Call(setX, EXACTLY_ONCE)
    val builder = FooBuilder()
    builder.init()
    return builder.build()
}

fun test_1() {
    buildFoo {
        setX(10)
    }
}

fun test_2(b: Boolean) {
    buildFoo {
        if (b) {
            setX(10)
        }
        setX(20)
    }
}
```

----------------------------------------------------

```kotlin
fun func_1() {
    contract {
        provides _Context_
    }
}

fun func_2() {
    contract {
        requires _Context_
    }
}

fun func_3(block: () -> Unit) {
    contract {
        block provides _Context_
    }
}

fun func_4(block: () -> Unit) {
    contract {
        block requires _Context_
    }
}
```