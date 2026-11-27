<?php

namespace Tests;

use Illuminate\Foundation\Testing\TestCase as BaseTestCase;

abstract class TestCase extends BaseTestCase
{
    protected function setUp(): void
    {
        parent::setUp();

        // CI tidak membangun aset frontend, jadi @vite tidak boleh mencari manifest.
        $this->withoutVite();
    }
}
