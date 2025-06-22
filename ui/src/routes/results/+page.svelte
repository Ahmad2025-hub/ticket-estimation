<script lang="ts">
	import { Input } from '$lib/components/ui/input/index';
	import { Label } from '$lib/components/ui/label/index';
	import { Button } from '$lib/components/ui/button/index';

	let secret = $state('');
</script>

<h1 class="scroll-m-20 text-4xl font-extrabold tracking-tight lg:text-5xl">Estimation Results</h1>

<div class="mx-auto my-8 w-fit rounded border-1 border-gray-200 bg-gray-100 px-3 py-2 shadow">
	<form class="flex w-full max-w-sm items-center space-x-2">
		<Label for="secret" class="mr-4">Secret:</Label>
		<Input
			type="password"
			id="secret"
			bind:value={secret}
			class="rounded border-1 border-gray-200 bg-gray-100/25 px-2 py-1"
		/>
		<Button type="submit" variant="submit">Submit</Button>
	</form>
</div>
